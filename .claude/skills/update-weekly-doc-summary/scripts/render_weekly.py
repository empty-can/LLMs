#!/usr/bin/env python3
"""週次サマリの Markdown を組み立てる。

体裁（frontmatter・見出し・注意事項・区分の見出しとその順）はテンプレート
`references/weekly-template.md` が決める。Claude（執筆担当）はテンプレートから作った
下書き（Markdown）の区分の見出しの下に項目を書くだけで、項目の無い区分の見出しの削除・
フッタ・「過去の週」一覧・アーカイブへの退避は本スクリプトが機械的に行う。

サブコマンド（通常の週）:
  scaffold --window <window.json> --out <draft.md> [--created YYYY-MM-DD]
          テンプレートの {{…}} を window.json から埋めて下書きを作る。
  prune    --draft <draft.md>
          項目の無い区分の見出し（### …）を見出しごと消し、テンプレートの案内コメントを外す。
  check    --window <window.json> --draft <draft.md>
          下書きを要約ルールの機械的な条件で検査する。違反があれば exit 1。
  render   --window <window.json> --draft <draft.md> [--summary-dir <dir>]
          検査に通った下書きから weekly.md を書く。既存の weekly.md は先に archives/weekly/ へ
          退避する（同じ週なら上書き）。フッタと「過去の週」一覧を付ける。

サブコマンド（その他）:
  official --meta <meta.json> --draft <draft.json> --out <path>
          公式 What's new を訳した週（W37 以前）のファイルを 1 本書く（遡及作成用。旧形式の JSON 下書き）。
  relist  --summary-dir <dir>
          weekly.md の「過去の週」一覧だけを archives/weekly/ から作り直す。
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REFS = HERE.parent / "references"
TEMPLATE = REFS / "weekly-template.md"
AREAS = REFS / "areas.json"

CHANGELOG_EN = "https://code.claude.com/docs/en/changelog"
WHATS_NEW = "https://code.claude.com/docs/{lang}/whats-new/{year}-w{week:02d}"
PAST_HEADING = "## 過去の週"
MAIN_HEADING = "## 主要な変更"
JST = dt.timezone(dt.timedelta(hours=9))

RE_GUIDE = re.compile(r"^<!-- guide:.*?-->\s*$")
RE_EVIDENCE_BLOCK = re.compile(r"<!-- evidence:.*?\n(.*?)-->\n?", re.S)
RE_EVIDENCE_LINE = re.compile(r"^(\d+\.\d+\.\d+) \| (.+)$")
RE_ITEM = re.compile(r"^- \[([^\]]+)\] (.+)$")
RE_H3 = re.compile(r"^### (.+?)\s*$")
RE_CODE = re.compile(r"`[^`]*`")


# --- 日付・版 -----------------------------------------------------------------

def ja_date(d: dt.date) -> str:
    return f"{d.year}年{d.month}月{d.day}日"


def ja_range(a: dt.date, b: dt.date) -> str:
    """旧形式（公式の翻訳週のアーカイブ用）。終了日の年・月を省く。"""
    if a.year != b.year:
        return f"{ja_date(a)}〜{ja_date(b)}"
    if a.month != b.month:
        return f"{ja_date(a)}〜{b.month}月{b.day}日"
    return f"{ja_date(a)}〜{b.day}日"


def ja_range_full(a: dt.date, b: dt.date) -> str:
    """新形式。終了日にも年と月を書く（要約ルール 0.）。"""
    return f"{ja_date(a)}〜{ja_date(b)}"


def anchor(v: str) -> str:
    return v.replace(".", "-")


def file_name(week: int, sunday: dt.date) -> str:
    return f"Week{week:02d}-{sunday.isoformat()}.md"


def releases_value(versions: list[str]) -> str:
    """frontmatter の 対象リリース の値。リンクで始まる値は YAML のため単引用符で囲む。"""
    if not versions:
        return "なし"
    link = lambda v: f"[v{v}]({CHANGELOG_EN}#{anchor(v)})"
    if len(versions) == 1:
        return f"'{link(versions[0])}'"
    return f"'{link(versions[0])} 〜 {link(versions[-1])}'"


def releases_line(versions: list[str]) -> str:
    """旧形式（公式の翻訳週）の本文下の箇条書き。"""
    if not versions:
        return "- 対象リリース: なし"
    rng = f"v{versions[0]}" if len(versions) == 1 else f"v{versions[0]} 〜 v{versions[-1]}"
    return f"- 対象リリース: {rng}（{len(versions)} リリース、[changelog（English）]({CHANGELOG_EN}#{anchor(versions[-1])})）"


# --- テンプレートと下書き -----------------------------------------------------

def template_categories() -> list[str]:
    """区分の表示名と並び（テンプレートの ### 見出しが正本）。"""
    return [m.group(1) for line in TEMPLATE.read_text(encoding="utf-8").splitlines() if (m := RE_H3.match(line))]


def area_names() -> set[str]:
    return {a["name"] for a in json.loads(AREAS.read_text(encoding="utf-8"))["areas"]}


def scaffold_text(w: dict, created: str) -> str:
    sunday = dt.date.fromisoformat(w["week_start"])
    versions = [v["version"] for v in w["versions"]]
    values = {
        "created": created,
        "week": f"{int(w['week']):02d}",
        "range": ja_range_full(sunday, sunday + dt.timedelta(days=6)),
        "releases": releases_value(versions),
    }
    text = TEMPLATE.read_text(encoding="utf-8")
    for k, v in values.items():
        text = text.replace("{{" + k + "}}", v)
    return text


def prune_text(text: str) -> str:
    """項目の無い ### 区分を見出しごと消し、案内コメントを外す。空行の連続を 1 つにする。"""
    lines = [l for l in text.splitlines() if not RE_GUIDE.match(l)]
    out: list[str] = []
    i = 0
    while i < len(lines):
        if RE_H3.match(lines[i]):
            j = i + 1
            while j < len(lines) and not (lines[j].startswith("## ") or RE_H3.match(lines[j]) or lines[j].startswith("<!-- evidence")):
                j += 1
            body = [l for l in lines[i + 1:j] if l.strip()]
            if body:
                out += lines[i:j]
            i = j
            continue
        out.append(lines[i])
        i += 1
    s = "\n".join(out)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.rstrip("\n") + "\n"


def split_draft(text: str) -> tuple[str, list[str]]:
    """下書きから evidence ブロックを取り出す。戻り値は（本文, evidence 行）。"""
    m = RE_EVIDENCE_BLOCK.search(text)
    if not m:
        return text, []
    ev = [l.strip() for l in m.group(1).splitlines() if RE_EVIDENCE_LINE.match(l.strip())]
    body = text[:m.start()] + text[m.end():]
    return re.sub(r"\n{3,}", "\n\n", body).rstrip("\n") + "\n", ev


def main_section(text: str) -> list[str]:
    """## 主要な変更 の下（次の ## または evidence まで）の行。"""
    lines = text.splitlines()
    try:
        s = lines.index(MAIN_HEADING)
    except ValueError:
        return []
    out = []
    for l in lines[s + 1:]:
        if l.startswith("## ") or l.startswith("<!-- evidence"):
            break
        out.append(l)
    return out


def items_of(text: str) -> list[tuple[str, list[str], str]]:
    """（区分, 機能領域, 項目名）の一覧。"""
    cat, out = None, []
    for l in main_section(text):
        if (m := RE_H3.match(l)):
            cat = m.group(1)
        elif (m := RE_ITEM.match(l)):
            out.append((cat or "", [a.strip() for a in m.group(1).split(",")], m.group(2)))
    return out


# --- 検査 -------------------------------------------------------------------

def check_md(text: str, versions: list[str]) -> list[str]:
    errs: list[str] = []
    body, ev = split_draft(text)
    if "{{" in body:
        errs.append("テンプレートの {{…}} が残っている（scaffold で作った下書きを使う）")
    if any(RE_GUIDE.match(l) for l in body.splitlines()):
        errs.append("案内コメント（<!-- guide: … -->）が残っている（prune を実行する）")
    if MAIN_HEADING not in body.splitlines():
        errs.append(f"「{MAIN_HEADING}」の見出しが無い")
    order = template_categories()
    sec = main_section(body)
    heads = [m.group(1) for l in sec if (m := RE_H3.match(l))]
    for h in heads:
        if h not in order:
            errs.append(f"区分の見出し「{h}」がテンプレートに無い")
    known = [h for h in heads if h in order]
    if known != sorted(known, key=order.index) or len(set(heads)) != len(heads):
        errs.append(f"区分の見出しの順がテンプレートと違う、または重複している: {heads}")
    # 空の区分（prune 漏れ）
    cur, filled = None, {}
    for l in sec:
        if (m := RE_H3.match(l)):
            cur = m.group(1)
            filled.setdefault(cur, False)
        elif cur and l.strip():
            filled[cur] = True
    for h, f in filled.items():
        if not f:
            errs.append(f"項目の無い区分の見出し「{h}」が残っている（prune を実行する）")
    items = items_of(body)
    has_model = any(l.startswith("> [!IMPORTANT]") for l in sec)
    if versions:
        if not 1 <= len(items) + (1 if has_model else 0) <= 6:
            errs.append(f"項目数 {len(items)} 件（新モデルを含め 1〜6 件。目安は 4 件、多くても 5 件＋新モデル）")
    else:
        if items or heads:
            errs.append("リリース 0 件の週に区分の節がある")
    names = area_names()
    for cat, areas, title in items:
        if not 1 <= len(areas) <= 3:
            errs.append(f"機能領域は 1〜3 個: [{', '.join(areas)}] {title}")
        for a in areas:
            if a not in names:
                errs.append(f"機能領域「{a}」が areas.json の語彙に無い: {title}")
        if title.rstrip().endswith("。"):
            errs.append(f"項目名は体言止めで「。」を付けない: {title}")
    # 文体・表記（本文 = ## 主要な変更 の下）
    prose = "\n".join(RE_CODE.sub("", l) for l in sec)
    for pat, msg in ((r"(です|ます)。", "「です・ます」が使われている（体言止めか常体で書く）"),
                     (r"スキル|フック|プラグイン", "skill / hook / plugin をカタカナで書いている（英語で書く）"),
                     (r"アルファ|ベータ", "アルファ・ベータをカタカナで書いている（α・β で書く）"),
                     (r"(?<![αβー])版", "「版」をリリースレベル（α版・β版・プレビュー版）以外に使っている（「バージョン」と書く）"),
                     (r"\$", "コード表記の外に `$` がある（GitHub で数式になる）")):
        if re.search(pat, prose):
            errs.append(msg)
    # 根拠
    need = len(items) + (1 if has_model else 0)
    if len(ev) < need:
        errs.append(f"evidence が {len(ev)} 件（項目数 {need} 件以上必要）")
    for e in ev:
        v = RE_EVIDENCE_LINE.match(e).group(1)
        if v not in versions:
            errs.append(f"evidence のバージョンが対象リリースに無い: {e!r}")
    return errs


# --- フッタ・過去の週 ---------------------------------------------------------

RE_FIELD = re.compile(r"^(\w+): (.*)$", re.M)


def footer(fields: list[tuple[str, str]], evidence: list[str]) -> list[str]:
    return ["<!--"] + [f"{k}: {v}" for k, v in fields] + [f"evidence: {e}" for e in evidence] + ["-->"]


def read_footer(text: str) -> dict[str, str]:
    m = re.search(r"<!--\n(.*?)\n-->\s*$", text, re.S)
    if not m:
        return {}
    out: dict[str, str] = {}
    for k, v in RE_FIELD.findall(m.group(1)):
        out.setdefault(k, v)
    return out


def week_label(text: str) -> str:
    """「過去の週」一覧に添えるその週の短いラベル。"""
    if MAIN_HEADING in text.splitlines():
        sec = main_section(text)
        for i, l in enumerate(sec):
            if l.startswith("> [!IMPORTANT]"):
                for l2 in sec[i + 1:]:
                    if (m := re.search(r"\*\*(.+?)\*\*", l2)):
                        return m.group(1)
                    if not l2.startswith(">"):
                        break
        items = items_of(text)
        if not items:
            return ""
        areas: list[str] = []
        for _, a, _ in items:
            areas += [x for x in a if x not in areas]
        shown = ", ".join(areas[:5]) + (" ほか" if len(areas) > 5 else "")
        return f"{len(items)} 件: {shown}"
    # 旧形式: 目玉段落の太字（機能名）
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
        label = f"Week {int(f['week']):02d}（{ja_range_full(sunday, sunday + dt.timedelta(days=6))}）"
        kind = "公式の翻訳" if f.get("source") == "official-whats-new" else "独自作成"
        title = week_label(t)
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

def load_window(p: str) -> dict:
    return json.loads(Path(p).read_text(encoding="utf-8"))


def cmd_scaffold(a) -> int:
    w = load_window(a.window)
    created = a.created or dt.datetime.now(JST).date().isoformat()
    write(Path(a.out), scaffold_text(w, created))
    print(a.out)
    return 0


def cmd_prune(a) -> int:
    p = Path(a.draft)
    write(p, prune_text(p.read_text(encoding="utf-8")))
    print(json.dumps({"draft": str(p), "categories": [c for c, _, _ in items_of(p.read_text(encoding="utf-8"))]}, ensure_ascii=False))
    return 0


def cmd_check(a) -> int:
    w = load_window(a.window)
    errs = check_md(Path(a.draft).read_text(encoding="utf-8"), [v["version"] for v in w["versions"]])
    print(json.dumps({"ok": not errs, "errors": errs}, ensure_ascii=False, indent=2))
    return 1 if errs else 0


def cmd_render(a) -> int:
    w = load_window(a.window)
    versions = [v["version"] for v in w["versions"]]
    draft = Path(a.draft).read_text(encoding="utf-8")
    errs = check_md(draft, versions)
    if errs:
        print(json.dumps({"ok": False, "errors": errs}, ensure_ascii=False, indent=2))
        return 1
    body, ev = split_draft(draft)
    fields = [("week", str(w["week"])), ("iso_year", str(w["iso_year"])), ("week_start", w["week_start"]),
              ("week_end", w["week_end"]), ("source", "changelog"), ("base_commit", w["base_commit"]),
              ("head_commit", w["head_commit"]), ("generated_at", dt.datetime.now(JST).isoformat(timespec="seconds")),
              ("covered_versions", " ".join(versions))]
    text = body.rstrip("\n") + "\n\n" + "\n".join(footer(fields, ev)) + "\n"
    sd = Path(a.summary_dir)
    sunday = dt.date.fromisoformat(w["week_start"])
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


def load_draft_json(p: str) -> dict:
    d = json.loads(Path(p).read_text(encoding="utf-8"))
    for k in ("headline", "also", "evidence"):
        if k not in d:
            raise SystemExit(f"draft に {k} が無い")
    return d


def cmd_official(a) -> int:
    """公式 What's new を訳した週（旧形式）を書く。"""
    m = json.loads(Path(a.meta).read_text(encoding="utf-8"))
    d = load_draft_json(a.draft)
    week, year = m["week"], m["iso_year"]
    monday = dt.date.fromisocalendar(year, week, 1)
    sunday = monday - dt.timedelta(days=1)
    friday = monday + dt.timedelta(days=4)
    rng = ja_range(sunday, sunday + dt.timedelta(days=6))
    note = (f"公式「What's new」の Week {week}（{ja_range(monday, friday)}）の一覧を、本リポジトリで日本語に訳したものです。"
            "コード例・デモ・その他の改善を含む全体は、公式の週別ページを参照してください。")
    bullets = [releases_line(m["covered_versions"]),
               f"- 公式の週別ページ: [日本語]({WHATS_NEW.format(lang='ja', year=year, week=week)}) / [English]({WHATS_NEW.format(lang='en', year=year, week=week)})"]
    fields = [("week", str(week)), ("iso_year", str(year)), ("week_start", sunday.isoformat()),
              ("week_end", (sunday + dt.timedelta(days=6)).isoformat()), ("source", "official-whats-new"),
              ("source_commit", m["source_commit"]), ("official_range", f"{m['official_first']} {m['official_last']}"),
              ("covered_versions", " ".join(m["covered_versions"]))]
    lines = ["---", f"対象週: Week {week:02d}（{rng}）", f"作成日: {m['created']}", "出典: 公式 What's new の翻訳", "---", "",
             f"# Claude Code 週次サマリ: Week {week:02d}（{rng}）", "", f"> {note}", ""]
    for part in (d["headline"], d["also"]):
        if part.strip():
            lines += [part.strip(), ""]
    lines += bullets + [""] + footer(fields, d["evidence"])
    out = Path(a.out) if a.out else Path(a.summary_dir) / "archives" / "weekly" / file_name(week, sunday)
    write(out, "\n".join(lines) + "\n")
    print(out)
    return 0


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
    s = sub.add_parser("scaffold")
    s.add_argument("--window", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--created")
    p = sub.add_parser("prune")
    p.add_argument("--draft", required=True)
    c = sub.add_parser("check")
    c.add_argument("--window", required=True)
    c.add_argument("--draft", required=True)
    r = sub.add_parser("render")
    r.add_argument("--window", required=True)
    r.add_argument("--draft", required=True)
    r.add_argument("--summary-dir", default="official-doc-update-summary/claude-code-docs")
    o = sub.add_parser("official")
    o.add_argument("--meta", required=True)
    o.add_argument("--draft", required=True)
    o.add_argument("--summary-dir", default="official-doc-update-summary/claude-code-docs")
    o.add_argument("--out")
    l = sub.add_parser("relist")
    l.add_argument("--summary-dir", default="official-doc-update-summary/claude-code-docs")
    a = ap.parse_args()
    return {"scaffold": cmd_scaffold, "prune": cmd_prune, "check": cmd_check, "render": cmd_render,
            "official": cmd_official, "relist": cmd_relist}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
