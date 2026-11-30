#!/usr/bin/env python3
"""週次サマリの Markdown を組み立てる（書式はこのスクリプトだけが決める）。

本文（目玉・その他・根拠）は Claude が JSON の下書きに書き、体裁・リンク・フッタ・
「過去の週」一覧・アーカイブへの退避は本スクリプトが機械的に行う。

サブコマンド:
  render  --window <window.json> --draft <draft.json> --summary-dir <dir> [--created YYYY-MM-DD]
          weekly_window.py の出力（window.json）と下書き（draft.json）から weekly.md を書く。
          既存の weekly.md は先に archives/weekly/ へ退避する（同じ週なら上書き）。
  official --meta <meta.json> --draft <draft.json> --out <path>
          公式 What's new を訳した週（W37 以前）のファイルを 1 本書く（遡及作成用）。
  relist  --summary-dir <dir>
          weekly.md の「過去の週」一覧だけを archives/weekly/ から作り直す。
  check   --window <window.json> --draft <draft.json>
          下書きを要約ルールの機械的な条件（形・件数・字数・根拠の版・`$`）で検査する。違反があれば exit 1。

draft.json の形:
  {"headline": "**<機能名>**: …", "also": "今週はほかに、…", "evidence": ["2.1.269 | claude plugin eval", …]}
  リリースが無い週・不具合修正だけの週は headline を "" にしてよい（also に本文を書く）。
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

CHANGELOG_EN = "https://code.claude.com/docs/en/changelog"
WHATS_NEW = "https://code.claude.com/docs/{lang}/whats-new/{year}-w{week:02d}"
PAST_HEADING = "## 過去の週"
WEEKDAY_JA = "月火水木金土日"


def ja_date(d: dt.date) -> str:
    return f"{d.year}年{d.month}月{d.day}日"


def ja_range(a: dt.date, b: dt.date) -> str:
    if a.year != b.year:
        return f"{ja_date(a)}〜{ja_date(b)}"
    if a.month != b.month:
        return f"{ja_date(a)}〜{b.month}月{b.day}日"
    return f"{ja_date(a)}〜{b.day}日"


def anchor(v: str) -> str:
    return v.replace(".", "-")


def file_name(week: int, sunday: dt.date) -> str:
    return f"Week{week:02d}-{sunday.isoformat()}.md"


def releases_line(versions: list[str]) -> str:
    if not versions:
        return "- 対象リリース: なし"
    rng = f"v{versions[0]}" if len(versions) == 1 else f"v{versions[0]} 〜 v{versions[-1]}"
    return f"- 対象リリース: {rng}（{len(versions)} リリース、[changelog（English）]({CHANGELOG_EN}#{anchor(versions[-1])})）"


def body(headline: str, also: str) -> list[str]:
    out = []
    if headline.strip():
        out += [headline.strip(), ""]
    if also.strip():
        out += [also.strip(), ""]
    return out


def footer(fields: list[tuple[str, str]], evidence: list[str]) -> list[str]:
    lines = ["<!--"] + [f"{k}: {v}" for k, v in fields] + [f"evidence: {e}" for e in evidence] + ["-->"]
    return lines


def doc(title_week: int, sunday: dt.date, created: str, source_label: str, note: str,
        headline: str, also: str, bullets: list[str], fields, evidence) -> str:
    rng = ja_range(sunday, sunday + dt.timedelta(days=6))
    lines = ["---", f"対象週: Week {title_week:02d}（{rng}）", f"作成日: {created}", f"出典: {source_label}", "---", "",
             f"# Claude Code 週次サマリ: Week {title_week:02d}（{rng}）", "", f"> {note}", ""]
    lines += body(headline, also)
    lines += bullets + [""]
    lines += footer(fields, evidence)
    return "\n".join(lines) + "\n"


# --- 過去の週 ---------------------------------------------------------------

RE_FIELD = re.compile(r"^(\w+): (.*)$", re.M)


def read_footer(text: str) -> dict[str, str]:
    m = re.search(r"<!--\n(.*?)\n-->\s*$", text, re.S)
    if not m:
        return {}
    out: dict[str, str] = {}
    for k, v in RE_FIELD.findall(m.group(1)):
        out.setdefault(k, v)
    return out


def headline_title(text: str) -> str:
    """本文の目玉段落の太字（機能名）を取り出す。目玉が無い週は空。"""
    after = text.split("\n> ", 1)[-1]
    for para in after.split("\n\n")[1:]:
        m = re.match(r"\*\*(.+?)\*\*", para.strip())
        if m:
            return m.group(1)
        if para.strip().startswith(("今週はほかに", "この週は", "- ")):
            return ""
    return ""


def strip_past(text: str) -> str:
    """weekly.md から「過去の週」節を外す（アーカイブには一覧を持たせない）。"""
    if PAST_HEADING not in text:
        return text
    head, rest = text.split(PAST_HEADING, 1)
    m = re.search(r"\n<!--\n", rest)
    tail = rest[m.start() + 1:] if m else ""
    return head.rstrip("\n") + "\n\n" + tail


def past_section(summary_dir: Path) -> list[str]:
    arch = summary_dir / "archives" / "weekly"
    files = sorted(arch.glob("Week*-*.md"), key=lambda p: p.name.split("-", 1)[1], reverse=True)
    if not files:
        return []
    lines = [PAST_HEADING, ""]
    for p in files:
        t = p.read_text(encoding="utf-8")
        f = read_footer(t)
        sunday = dt.date.fromisoformat(f["week_start"])
        label = f"Week {int(f['week']):02d}（{ja_range(sunday, sunday + dt.timedelta(days=6))}）"
        kind = "公式の翻訳" if f.get("source") == "official-whats-new" else "独自作成"
        title = headline_title(t)
        tail = f" — {title}" if title else ""
        lines.append(f"- [{label}](./archives/weekly/{p.name})（{kind}）{tail}")
    return lines + [""]


def with_past(text: str, summary_dir: Path) -> str:
    text = strip_past(text)
    sec = past_section(summary_dir)
    if not sec:
        return text
    i = text.rfind("\n<!--\n")
    return text[:i + 1] + "\n".join(sec) + "\n" + text[i + 1:]


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def rotate(summary_dir: Path) -> Path | None:
    """既存の weekly.md を archives/weekly/<WeekNN-日曜>.md へ退避する。"""
    cur = summary_dir / "weekly.md"
    if not cur.exists():
        return None
    t = cur.read_text(encoding="utf-8")
    f = read_footer(t)
    dst = summary_dir / "archives" / "weekly" / file_name(int(f["week"]), dt.date.fromisoformat(f["week_start"]))
    write(dst, strip_past(t))
    cur.unlink()
    return dst


# --- サブコマンド -----------------------------------------------------------

def load_draft(p: str) -> dict:
    d = json.loads(Path(p).read_text(encoding="utf-8"))
    for k in ("headline", "also", "evidence"):
        if k not in d:
            raise SystemExit(f"draft に {k} が無い")
    if not d["also"].strip():
        raise SystemExit("draft の also が空")
    return d


def cmd_render(a) -> int:
    w = json.loads(Path(a.window).read_text(encoding="utf-8"))
    d = load_draft(a.draft)
    sd = Path(a.summary_dir)
    created = a.created or dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).date().isoformat()
    sunday = dt.date.fromisoformat(w["week_start"])
    versions = [v["version"] for v in w["versions"]]
    sat = sunday + dt.timedelta(days=6)
    note = ("本リポジトリが Claude Code の changelog から独自にまとめたものです（公式「What's new」は Week 37 で更新が止まっています）。"
            f"{ja_date(sunday)}（日）15:00 〜 {sat.month}月{sat.day}日（土）15:00（JST）の取り込みで新たに載った版が対象です。"
            "Desktop アプリ単独の更新は changelog に載らないため含みません。")
    fields = [("week", str(w["week"])), ("iso_year", str(w["iso_year"])), ("week_start", w["week_start"]),
              ("week_end", w["week_end"]), ("source", "changelog"), ("base_commit", w["base_commit"]),
              ("head_commit", w["head_commit"]), ("generated_at", dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).isoformat(timespec="seconds")),
              ("covered_versions", " ".join(versions))]
    text = doc(w["week"], sunday, created, "Claude Code changelog からの独自作成", note,
               d["headline"], d["also"], [releases_line(versions)], fields, d["evidence"])
    cur = sd / "weekly.md"
    cur_start = read_footer(cur.read_text(encoding="utf-8")).get("week_start") if cur.exists() else None
    if cur_start and w["week_start"] < cur_start:
        # weekly.md より古い週の作り直し: weekly.md は動かさず、アーカイブへ直接書いて一覧だけ更新する
        dst = sd / "archives" / "weekly" / file_name(w["week"], sunday)
        write(dst, text)
        write(cur, with_past(cur.read_text(encoding="utf-8"), sd))
        print(json.dumps({"weekly": str(cur), "archived": str(dst), "older_week": True}, ensure_ascii=False))
        return 0
    if cur_start == w["week_start"]:
        cur.unlink()  # 同じ週の作り直し（退避しない）
    moved = rotate(sd)
    write(cur, with_past(text, sd))
    print(json.dumps({"weekly": str(cur), "archived": str(moved) if moved else None}, ensure_ascii=False))
    return 0


def cmd_official(a) -> int:
    m = json.loads(Path(a.meta).read_text(encoding="utf-8"))
    d = load_draft(a.draft)
    week, year = m["week"], m["iso_year"]
    monday = dt.date.fromisocalendar(year, week, 1)
    sunday = monday - dt.timedelta(days=1)
    friday = monday + dt.timedelta(days=4)
    note = (f"公式「What's new」の Week {week}（{ja_range(monday, friday)}）の一覧を、本リポジトリで日本語に訳したものです。"
            "コード例・デモ・その他の改善を含む全体は、公式の週別ページを参照してください。")
    bullets = [releases_line(m["covered_versions"]),
               f"- 公式の週別ページ: [日本語]({WHATS_NEW.format(lang='ja', year=year, week=week)}) / [English]({WHATS_NEW.format(lang='en', year=year, week=week)})"]
    fields = [("week", str(week)), ("iso_year", str(year)), ("week_start", sunday.isoformat()),
              ("week_end", (sunday + dt.timedelta(days=6)).isoformat()), ("source", "official-whats-new"),
              ("source_commit", m["source_commit"]), ("official_range", f"{m['official_first']} {m['official_last']}"),
              ("covered_versions", " ".join(m["covered_versions"]))]
    text = doc(week, sunday, m["created"], "公式 What's new の翻訳", note, d["headline"], d["also"], bullets, fields, d["evidence"])
    out = Path(a.out) if a.out else Path(a.summary_dir) / "archives" / "weekly" / file_name(week, sunday)
    write(out, text)
    print(out)
    return 0


RE_BOLD = re.compile(r"\*\*(.+?)\*\*")
RE_CODE = re.compile(r"`[^`]*`")
LIMITS = {"headline": (50, 180), "also": (120, 300)}  # 要約ルール 1. の目安（字数）


def check_draft(d: dict, versions: list[str]) -> list[str]:
    """要約ルールのうち機械的に確かめられるもの。違反の一覧を返す。"""
    errs = []
    h, al, ev = d["headline"].strip(), d["also"].strip(), d["evidence"]
    if versions and h:
        if not h.startswith("**") or "**: " not in h.split("\n")[0]:
            errs.append("headline は `**<機能名>**: ` で始める")
        if not al.startswith("今週はほかに、"):
            errs.append("also は「今週はほかに、」で始める")
        n_also = len(RE_BOLD.findall(al))
        if not 3 <= n_also <= 4:
            errs.append(f"also の太字（項目）は 3〜4 件（現在 {n_also} 件）")
        for k, txt in (("headline", h), ("also", al)):
            lo, hi = LIMITS[k]
            n = len(txt)
            if not lo <= n <= hi:
                errs.append(f"{k} の長さ {n} 字が目安 {lo}〜{hi} 字の外")
        need = 1 + n_also
        if len(ev) < need:
            errs.append(f"evidence が {len(ev)} 件（太字の項目数 {need} 件以上必要）")
    if not versions and h:
        errs.append("リリース 0 件の週に headline がある")
    for e in ev:
        v = e.split("|", 1)[0].strip()
        if "|" not in e or v not in versions:
            errs.append(f"evidence の版が対象版に無い、または形式違反: {e!r}")
    for k, txt in (("headline", h), ("also", al)):
        if "$" in RE_CODE.sub("", txt):
            errs.append(f"{k} にコード表記の外の `$` がある（GitHub で数式になる）")
        if "\n" in txt:
            errs.append(f"{k} に改行がある（1 段落で書く）")
    return errs


def cmd_check(a) -> int:
    w = json.loads(Path(a.window).read_text(encoding="utf-8"))
    errs = check_draft(load_draft(a.draft), [v["version"] for v in w["versions"]])
    print(json.dumps({"ok": not errs, "errors": errs}, ensure_ascii=False, indent=2))
    return 1 if errs else 0


def cmd_relist(a) -> int:
    cur = Path(a.summary_dir) / "weekly.md"
    write(cur, with_past(cur.read_text(encoding="utf-8"), Path(a.summary_dir)))
    print(cur)
    return 0


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("render")
    r.add_argument("--window", required=True)
    r.add_argument("--draft", required=True)
    r.add_argument("--summary-dir", default="official-doc-update-summary/claude-code-docs")
    r.add_argument("--created")
    o = sub.add_parser("official")
    o.add_argument("--meta", required=True)
    o.add_argument("--draft", required=True)
    o.add_argument("--summary-dir", default="official-doc-update-summary/claude-code-docs")
    o.add_argument("--out")
    l = sub.add_parser("relist")
    l.add_argument("--summary-dir", default="official-doc-update-summary/claude-code-docs")
    c = sub.add_parser("check")
    c.add_argument("--window", required=True)
    c.add_argument("--draft", required=True)
    a = ap.parse_args()
    return {"render": cmd_render, "official": cmd_official, "relist": cmd_relist, "check": cmd_check}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
