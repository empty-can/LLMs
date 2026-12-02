---
name: update-weekly-doc-summary
description: Claude Code の changelog から、公式「What's new」の一覧と同じ粒度の週次サマリ（official-doc-update-summary/claude-code-docs/weekly.md）を作る。前の週の weekly.md は archives/weekly/ へ退避する。週次 bot（run-weekly-summary.ps1）から --automated 付きで起動されるほか、手動で特定の週を作り直すときにも使う。
argument-hint: "[--week-start YYYY-MM-DD] [--automated]"
---

# update-weekly-doc-summary

公式の What's new（`code.claude.com/docs/en/whats-new`）は Week 37（2026-09-07〜11）で更新が止まった。本 Skill は、その一覧の 1 週分（目玉 1 件＋その他 3 件）と同じ粒度の週次サマリを、**Claude Code の changelog だけ**を入力に作る。

- 選定の観点・書きぶり・文章量は [`references/weekly-rules.md`](references/weekly-rules.md) に従う（**必ず最初に全文を読む**）
- 体裁（frontmatter・見出し・リンク・フッタ・「過去の週」一覧）とアーカイブへの退避は `scripts/render_weekly.py` が決める。**Markdown を直接書かない**。Claude が書くのは下書きの JSON だけ

## 引数

| 引数 | 意味 |
|---|---|
| `--week-start YYYY-MM-DD` | 対象週の日曜（JST）。省略時は締め済みの直近週（`--latest`） |
| `--automated` | 無人実行。手順 5 のレビューを必須にする |

## 対象期間（ユーザー合意済み・変えない）

- 週は **JST の日曜始まり**。対象週の取り込み分 = **日曜 15:00 〜 土曜 15:00 の 7 回の取り込み**
- 差分の起点 = 前週土曜 15:00 の取り込み後の commit、終点 = 当週土曜 15:00 の取り込み後の commit（`HEAD` ではない）
- 週番号 = 日曜の翌日（月曜）の ISO 週番号（公式の Week N と同じ数え方）
- ファイル名 = `Week<NN>-<対象週の日曜>.md`（例: `Week38-2026-09-13.md`）
- 前週のサマリのフッタ `covered_versions` に載っている版は対象から除く（公式 W37 の v2.1.269 と重複させないため）

これらは `scripts/weekly_window.py` が計算する。自分で日付や commit を決めない。

## 作業ディレクトリ

`work/weekly-summary-bot/`（Git 管理外）。以下 `$W` と書く。

## 手順

### 1. 範囲と抜粋を作る

単純コマンドで 1 回だけ実行する（無人実行では複合コマンドやリダイレクトが却下される）。

```
python .claude/skills/update-weekly-doc-summary/scripts/weekly_window.py --latest --summary-dir official-doc-update-summary/claude-code-docs --out work/weekly-summary-bot/extract.md --candidates work/weekly-summary-bot/candidates.md --json work/weekly-summary-bot/window.json
```

`--week-start` が指定されていれば `--latest` の代わりに `--week-start <日付>` を渡す。

出力の JSON（`$W/window.json`）で次を確かめる:

- `versions` … 対象版。**0 件なら**要約ルール 4. の「リリース 0 件」の下書きにする
- `versions_missing_body` … 空であること。空でなければ中止して報告する
- `excluded_as_covered_by_prev` … 前週と重複して除いた版（参考）

### 2. 要約ルールと候補を読む

1. `references/weekly-rules.md` を全文読む
2. `$W/candidates.md` を全文読む（不具合修正の欄は、設定・環境変数・挙動の変化を伴う行だけが残っている）
3. 判断に迷う項目は `$W/extract.md`（全文）を Grep で確かめる

### 3. 下書きを書く

`$W/draft.json` を Write で書く:

```json
{
  "headline": "**<機能名>**: <何ができるか>。<うれしさ・条件>。",
  "also": "今週はほかに、**A** は…。**B** …。**C** …。",
  "evidence": ["2.1.280 | Claude Opus 5.5", "2.1.281 | /foo", "2.1.282 | bar 設定", "2.1.282 | baz"]
}
```

- `evidence` は、取り上げた各項目（目玉 1 件＋その他の各太字）の根拠の版と、短い名前を `"<版> | <名前>"` で書く。**1 項目に版が複数あれば、項目の数だけ行を足してよい**
- 項目の事実（数値・プラン・OS・提供段階・名前）は、すべて根拠の版の changelog の行にあるものだけを書く。**書いたら、その語を `$W/extract.md` で Grep して実在を確かめる**
- 新モデルの価格は「100 万トークンあたり N ドル／M ドル」と書く（`$` は使わない）
- 書き終えたら、要約ルール 8.「書き終えたときのセルフチェック」を全項目確かめる。特に、**各項目が changelog の変更区分のいずれに当たる内容かが明確な記載になっているか**（要約ルール 3.3・4.）

### 4. 機械検査

```
python .claude/skills/update-weekly-doc-summary/scripts/render_weekly.py check --window work/weekly-summary-bot/window.json --draft work/weekly-summary-bot/draft.json
```

`"ok": false` なら `errors` を直して再実行する。

### 5. 第三者レビュー（`--automated` では必須。**整形の前に行う**）

`weekly-summary-reviewer` Agent を起動し、次を渡す:

- `WINDOW` = `work/weekly-summary-bot/window.json`
- `DRAFT` = `work/weekly-summary-bot/draft.json`
- `EXTRACT` = `work/weekly-summary-bot/extract.md`

`FAIL` なら指摘を直し、手順 4 からやり直す。**最大 3 回**で `PASS` にならなければ、整形せずに終了する（`--automated` では失敗として報告する）。修正の際も、書き足した語は `$W/extract.md` で Grep して裏を取る（修正で足した文が次の FAIL を生みやすい）。

`PASS` になったら、レビュアーの出力の `VERDICT:` の行をそのまま `$W/review-verdict.txt` に Write で書く（ラッパーはこのファイルが `VERDICT: PASS` で始まることを確かめてから commit する）。

### 6. 整形

```
python .claude/skills/update-weekly-doc-summary/scripts/render_weekly.py render --window work/weekly-summary-bot/window.json --draft work/weekly-summary-bot/draft.json
```

`render` は、既存の `weekly.md` を `archives/weekly/<WeekNN-日曜>.md` へ退避してから新しい `weekly.md` を書き、末尾に「過去の週」の一覧を作り直す。同じ週の `weekly.md` が既にあれば、退避せずに置き換える。`weekly.md` より古い週を作り直したときは、`weekly.md` は動かさずにアーカイブへ直接書く。

### 7. 終了

commit・push はしない（ラッパー、または手動なら人が行う）。最後に、対象週・対象版の範囲・目玉の機能名・レビュー結果を 1〜3 行で報告する。
