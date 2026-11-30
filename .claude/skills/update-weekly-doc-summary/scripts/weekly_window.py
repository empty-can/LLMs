#!/usr/bin/env python3
"""週次サマリの対象範囲（対象週・base/head commit・対象版）を決め、changelog の抜粋を書き出す。

対象週の定義（.claude/skills/update-weekly-doc-summary/SKILL.md「対象期間」と一致させる）:
  - 週は JST の日曜始まり。対象週 S（日曜）の取り込み分 = 日曜 15:00 〜 土曜 15:00 の 7 回の取り込み
  - base = S の 15:00 JST より前で最後の commit（= 前週土曜 15:00 の取り込み後の状態）
  - head = S+7 日 の 15:00 JST より前で最後の commit（= 当週土曜 15:00 の取り込み後の状態）
  - 週番号 = S の翌日（月曜）の ISO 週番号（公式 What's new の Week N と一致する）
  - 対象版 = head 時点の changelog にあって base 時点の changelog に無い版から、
    前週のサマリのフッタ `covered_versions` に載っている版を除いたもの
    （公式 W37 は v2.1.269 まで載せたが、v2.1.269 が取り込まれたのは 9/13 で、
     取り込み時刻の規則だけでは W38 と重複する。前週が掲載済みの版を除いて継ぎ目を合わせる）

changelog の所在は時期で異なる:
  - 2026-11-03 以降: official-llms-txts/code.claude.com/docs/en/changelog.md（GFM の `**2.1.N**`）
  - それ以前: llms-full.txt の `Source: https://code.claude.com/docs/en/changelog` 節
    （2026-10-21 より前は MDX の `<Update label="2.1.N" description="...">`、以後は GFM）
版の本文は head 時点の en/changelog.md から取る。head に en/changelog.md が無い遡及分は、
作業ツリーの en/changelog.md から取る（出力の body_source に明記する）。

使い方:
  python weekly_window.py --week-start 2026-09-13 --out <抜粋.md>   # 対象週を指定
  python weekly_window.py --latest --out <抜粋.md>                  # 完了済みの直近週
  --prev <前週のサマリ.md> を付けると、そのフッタの covered_versions を対象版から除く
標準出力に JSON（week / base / head / versions 等）を出す。
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

JST = dt.timezone(dt.timedelta(hours=9))
CUTOFF_HOUR = 15  # 取り込み bot の起動時刻（JST）
CHANGELOG_MD = "official-llms-txts/code.claude.com/docs/en/changelog.md"
LLMS_FULL = "official-llms-txts/code.claude.com/docs/llms-full.txt"
CHANGELOG_URL = "https://code.claude.com/docs/en/changelog.md"

RE_GFM_VER = re.compile(r"^\*\*(\d+\.\d+\.\d+)\*\*\s*$")
RE_MDX_VER = re.compile(r'^<Update label="(\d+\.\d+\.\d+)"')
RE_DATE = re.compile(r"^([A-Z][a-z]+ \d{1,2}, \d{4})\s*$")


def git(repo: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {r.stderr.decode('utf-8', 'replace')}")
    return r.stdout.decode("utf-8")


def git_show(repo: Path, commit: str, path: str) -> str | None:
    r = subprocess.run(["git", "-C", str(repo), "show", f"{commit}:{path}"], capture_output=True)
    if r.returncode != 0:
        return None
    return r.stdout.decode("utf-8")


def commit_before(repo: Path, ref: str, when: dt.datetime) -> tuple[str, str]:
    """ref の first-parent 履歴で、author date が when より前の最後の commit。"""
    out = git(repo, "log", "--first-parent", "--format=%H %at", ref)
    limit = when.timestamp()
    for line in out.splitlines():
        h, at = line.split()
        if int(at) < limit:
            return h, dt.datetime.fromtimestamp(int(at), JST).isoformat()
    raise SystemExit(f"{when.isoformat()} より前の commit が見つからない")


def ver_key(v: str) -> tuple[int, ...]:
    return tuple(int(x) for x in v.split("."))


def versions_in_changelog_md(text: str) -> list[str]:
    return [m.group(1) for l in text.splitlines() if (m := RE_GFM_VER.match(l))]


def versions_in_llms_full(text: str) -> list[str]:
    lines = text.splitlines()
    start = None
    for i, l in enumerate(lines):
        if l.strip() == "Source: https://code.claude.com/docs/en/changelog":
            start = i
            break
    if start is None:
        return []
    out = []
    for l in lines[start + 1:]:
        if l.startswith("Source: "):
            break
        m = RE_GFM_VER.match(l) or RE_MDX_VER.match(l)
        if m:
            out.append(m.group(1))
    return out


def versions_at(repo: Path, commit: str) -> tuple[list[str], str]:
    md = git_show(repo, commit, CHANGELOG_MD)
    if md is not None:
        return versions_in_changelog_md(md), CHANGELOG_MD
    full = git_show(repo, commit, LLMS_FULL)
    if full is None:
        raise SystemExit(f"{commit} に changelog の所在が無い")
    return versions_in_llms_full(full), LLMS_FULL + " (changelog 節)"


def split_bodies(text: str) -> dict[str, tuple[str, str]]:
    """en/changelog.md を {版: (日付, 本文)} に分解する。"""
    lines = text.splitlines()
    idx = [(i, m.group(1)) for i, l in enumerate(lines) if (m := RE_GFM_VER.match(l))]
    out = {}
    for k, (i, v) in enumerate(idx):
        end = idx[k + 1][0] if k + 1 < len(idx) else len(lines)
        body = lines[i + 1:end]
        date = ""
        for j, l in enumerate(body[:4]):
            m = RE_DATE.match(l)
            if m:
                date = m.group(1)
                body = body[j + 1:]
                break
        out[v] = (date, "\n".join(body).strip("\n"))
    return out


def week_label(sunday: dt.date) -> tuple[int, int]:
    iso = (sunday + dt.timedelta(days=1)).isocalendar()
    return iso[0], iso[1]


def latest_complete_sunday(now: dt.datetime) -> dt.date:
    """head の締め（翌週日曜 15:00）を過ぎた週のうち最新の日曜。"""
    d = now.astimezone(JST).date()
    sunday = d - dt.timedelta(days=(d.weekday() + 1) % 7)  # 今日以前で最も近い日曜
    while dt.datetime.combine(sunday + dt.timedelta(days=7), dt.time(CUTOFF_HOUR), JST) > now:
        sunday -= dt.timedelta(days=7)
    return sunday


RE_COVERED = re.compile(r"^covered_versions:\s*(.*)$", re.M)


def covered_versions(path: Path) -> list[str]:
    """サマリのフッタ（HTML コメント内）の `covered_versions: 2.1.263 2.1.264 ...` を読む。"""
    m = RE_COVERED.search(path.read_text(encoding="utf-8"))
    if not m:
        raise SystemExit(f"{path} のフッタに covered_versions が無い")
    return m.group(1).split()


RE_WEEK_START = re.compile(r"^week_start:\s*(\d{4}-\d{2}-\d{2})\s*$", re.M)


def find_prev(summary_dir: Path, sunday: dt.date) -> Path | None:
    """weekly.md と archives/weekly/*.md のうち、week_start が対象週より前で最新のもの。"""
    best = None
    for p in [summary_dir / "weekly.md", *sorted((summary_dir / "archives" / "weekly").glob("Week*.md"))]:
        if not p.exists():
            continue
        m = RE_WEEK_START.search(p.read_text(encoding="utf-8"))
        if m and dt.date.fromisoformat(m.group(1)) < sunday and (best is None or m.group(1) > best[0]):
            best = (m.group(1), p)
    return best[1] if best else None


RE_FIX_HEAD = re.compile(r"^\*\*\d+ bug fix(es)?\*\*\s*$")
RE_SECTION = re.compile(r"^\*\*[A-Z][A-Za-z ]*\*\*\s*$")
# 不具合修正のうち、新しい設定・環境変数・挙動の変化を伴うもの（要約ルール 2.2 の最後の条件の候補）
RE_FIX_KEEP = re.compile(r"`[A-Z][A-Z0-9_]{3,}`|\bset `|setting|\bnow (fails|stops|asks|waits|refuses)", re.I)


def write_candidates(path: Path, week: int, sunday, saturday, versions: list[str], bodies) -> dict:
    """選定用の抜粋。Added / Changed 等の欄は全部、不具合修正の欄は RE_FIX_KEEP に当たる行だけ残す。"""
    parts = [f"# 候補抜粋: Week {week:02d}（{sunday} 〜 {saturday} JST の取り込み分）", "",
             "不具合修正の欄は、設定・環境変数・挙動の変化を伴う行だけを残している（全文は抜粋ファイル側）。", ""]
    n_fix = n_kept = 0
    for v in reversed(versions):
        date, body = bodies.get(v, ("", "(本文なし)"))
        out, in_fix = [], False
        for l in body.split("\n"):
            if RE_FIX_HEAD.match(l):
                in_fix = True
                out.append(l)
                continue
            if RE_SECTION.match(l):
                in_fix = False
            if in_fix and l.startswith("* "):
                n_fix += 1
                if not RE_FIX_KEEP.search(l):
                    continue
                n_kept += 1
            if in_fix and not l.strip():
                continue
            out.append(l)
        parts += [f"## {v}（{date}）", "", "\n".join(out).strip("\n"), ""]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts), encoding="utf-8", newline="\n")
    return {"path": str(path), "fixed_total": n_fix, "fixed_kept": n_kept}


def anchor(v: str) -> str:
    return v.replace(".", "-")


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--week-start", help="対象週の日曜（YYYY-MM-DD, JST）")
    g.add_argument("--latest", action="store_true", help="完了済みの直近週")
    ap.add_argument("--ref", default="bot/doc-summary", help="履歴を辿る ref（既定 bot/doc-summary）")
    ap.add_argument("--repo", default=".", help="リポジトリルート")
    ap.add_argument("--out", help="changelog 抜粋（Markdown）の書き出し先")
    ap.add_argument("--candidates", help="選定用の候補抜粋の書き出し先（不具合修正の欄は設定・環境変数を伴うものだけ残す）")
    ap.add_argument("--prev", help="前週のサマリ（フッタの covered_versions を対象版から除く）")
    ap.add_argument("--summary-dir", help="--prev を自動で選ぶ: weekly.md と archives/weekly/ のうち対象週より前で最新の週")
    ap.add_argument("--json", help="標準出力と同じ JSON をこのパスにも書く")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    repo = Path(a.repo).resolve()
    if a.latest:
        sunday = latest_complete_sunday(dt.datetime.now(JST))
    else:
        sunday = dt.date.fromisoformat(a.week_start)
        if sunday.weekday() != 6:
            raise SystemExit(f"{sunday} は日曜ではない")
    saturday = sunday + dt.timedelta(days=6)
    t0 = dt.datetime.combine(sunday, dt.time(CUTOFF_HOUR), JST)
    t1 = t0 + dt.timedelta(days=7)
    if t1 > dt.datetime.now(JST):
        raise SystemExit(f"対象週 {sunday} はまだ締まっていない（締め {t1.isoformat()}）")

    base, base_at = commit_before(repo, a.ref, t0)
    head, head_at = commit_before(repo, a.ref, t1)
    vb, src_b = versions_at(repo, base)
    vh, src_h = versions_at(repo, head)
    prev_path = Path(a.prev) if a.prev else (find_prev(Path(a.summary_dir), sunday) if a.summary_dir else None)
    prev_cov = set(covered_versions(prev_path)) if prev_path else set()
    raw_new = set(vh) - set(vb)
    excluded = sorted(raw_new & prev_cov, key=ver_key)
    new = sorted(raw_new - prev_cov, key=ver_key)

    head_md = git_show(repo, head, CHANGELOG_MD)
    if head_md is not None:
        bodies, body_src = split_bodies(head_md), f"{head[:7]}:{CHANGELOG_MD}"
    else:
        bodies, body_src = split_bodies((repo / CHANGELOG_MD).read_text(encoding="utf-8")), f"作業ツリー:{CHANGELOG_MD}（遡及分）"

    iso_year, iso_week = week_label(sunday)
    missing = [v for v in new if v not in bodies]
    info = {
        "week": iso_week,
        "iso_year": iso_year,
        "week_start": sunday.isoformat(),
        "week_end": saturday.isoformat(),
        "file_name": f"Week{iso_week:02d}-{sunday.isoformat()}.md",
        "base_commit": base, "base_at": base_at, "base_source": src_b,
        "head_commit": head, "head_at": head_at, "head_source": src_h,
        "versions": [{"version": v, "date": bodies.get(v, ("", ""))[0]} for v in new],
        "first_version": new[0] if new else None,
        "last_version": new[-1] if new else None,
        "first_link": f"{CHANGELOG_URL}#{anchor(new[0])}" if new else None,
        "last_link": f"{CHANGELOG_URL}#{anchor(new[-1])}" if new else None,
        "prev_summary": str(prev_path) if prev_path else None,
        "excluded_as_covered_by_prev": excluded,
        "covered_versions_line": "covered_versions: " + " ".join(new),
        "body_source": body_src,
        "versions_missing_body": missing,
    }

    if a.out:
        parts = [f"# changelog 抜粋: Week {iso_week:02d}（{sunday} 〜 {saturday} JST の取り込み分）", "",
                 f"- base: {base} ({base_at})", f"- head: {head} ({head_at})",
                 f"- 版: {len(new)} 件 / 本文の出典: {body_src}", ""]
        for v in reversed(new):  # changelog と同じく新しい版を上に
            date, body = bodies.get(v, ("", "(本文なし)"))
            parts += [f"## {v}（{date}）", "", body, ""]
        p = Path(a.out)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(parts), encoding="utf-8", newline="\n")
        info["extract"] = str(p)
    if a.candidates:
        info["candidates"] = write_candidates(Path(a.candidates), iso_week, sunday, saturday, new, bodies)

    text = json.dumps(info, ensure_ascii=False, indent=2) + "\n"
    sys.stdout.write(text)
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(text, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
