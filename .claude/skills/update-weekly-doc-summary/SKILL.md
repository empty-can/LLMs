---
name: update-weekly-doc-summary
description: Claude Code の changelog から、公式「What's new」の一覧と同じ粒度の週次サマリ（official-doc-update-summary/claude-code-docs/weekly.md）を作る。前の週の weekly.md は archives/weekly/ へ退避する。週次 bot（run-weekly-summary.ps1）から --automated 付きで起動されるほか、手動で特定の週を作り直すときにも使う。
argument-hint: "[--week-start YYYY-MM-DD] [--automated]"
---

# update-weekly-doc-summary

公式の What's new（`code.claude.com/docs/en/whats-new`）は Week 37（2026-09-07〜11）で更新が止まった。本 Skill は、その一覧の 1 週分（公式の「目玉 1 件＋その他 3 件」）と同じ粒度の週次サマリを、**Claude Code の changelog だけ**を入力に作る。

- 選定の観点・書きぶり・変更区分・機能領域は [`references/weekly-rules.md`](references/weekly-rules.md) に従う（**必ず最初に全文を読む**）
- 体裁（frontmatter・見出し・注意事項・変更区分の見出しとその順）は [`references/weekly-template.md`](references/weekly-template.md) が決める。`scripts/render_weekly.py scaffold` がテンプレートから下書きを作るので、Claude は**下書きの区分の見出しの下に項目を書くだけ**。見出し・frontmatter・注意事項は書き換えない
- 項目の無い区分の見出しの削除、フッタ、「過去の週」一覧、アーカイブへの退避は `render_weekly.py` が機械的に行う

## 引数

| 引数 | 意味 |
|---|---|
| `--week-start YYYY-MM-DD` | 対象週の日曜（JST）。省略時は締め済みの直近週（`--latest`） |
| `--automated` | 無人実行。手順 7 のレビューを必須にする |

## 対象期間（ユーザー合意済み・変えない）

- 週は **JST の日曜始まり**。対象週の取り込み分 = **日曜 15:00 〜 土曜 15:00 の 7 回の取り込み**
- 差分の起点 = 前週土曜 15:00 の取り込み後の commit、終点 = 当週土曜 15:00 の取り込み後の commit（`HEAD` ではない）
- 週番号 = 日曜の翌日（月曜）の ISO 週番号（公式の Week N と同じ数え方）
- ファイル名 = `Week<NN>-<対象週の日曜>.md`（例: `Week38-2026-09-13.md`）
- 前週のサマリのフッタ `covered_versions` に載っているバージョンは対象から除く（公式 W37 の v2.1.269 と重複させないため）

これらは `scripts/weekly_window.py` が計算する。自分で日付や commit を決めない。

## 作業ディレクトリ

`work/weekly-summary-bot/`（Git 管理外）。以下 `$W` と書く。

## 手順

コマンドは、どれも単純コマンドで 1 回ずつ実行する（無人実行では複合コマンドやリダイレクトが却下される）。

### 1. 範囲と抜粋を作る

```
python .claude/skills/update-weekly-doc-summary/scripts/weekly_window.py --latest --summary-dir official-doc-update-summary/claude-code-docs --out work/weekly-summary-bot/extract.md --candidates work/weekly-summary-bot/candidates.md --json work/weekly-summary-bot/window.json
```

`--week-start` が指定されていれば `--latest` の代わりに `--week-start <日付>` を渡す。

出力の JSON（`$W/window.json`）で次を確かめる:

- `versions` … 対象のバージョン。**0 件なら**要約ルール 6. の「リリース 0 件」の形にする
- `versions_missing_body` … 空であること。空でなければ中止して報告する
- `excluded_as_covered_by_prev` … 前週と重複して除いたバージョン（参考）

### 2. 要約ルール・語彙・候補を読む

1. `references/weekly-rules.md` を全文読む
2. `references/areas.json`（機能領域の語彙）を読む
3. `$W/candidates.md` を全文読む（不具合修正の欄は、設定・環境変数・挙動の変化を伴う行だけが残っている）
4. 判断に迷う項目は `$W/extract.md`（全文）を Grep で確かめる

### 3. 下書きをテンプレートから作る

```
python .claude/skills/update-weekly-doc-summary/scripts/render_weekly.py scaffold --window work/weekly-summary-bot/window.json --out work/weekly-summary-bot/draft.md
```

`$W/draft.md` に、frontmatter・見出し・注意事項・`## 主要な変更`・6 つの区分の見出し・evidence の記入欄が入る。

### 4. 項目を書く

`$W/draft.md` を Edit で書き換える。

- 各項目を、その変更区分（要約ルール 4.）の `### <表示名>` の見出しの下に `- [<機能領域>] <項目名>` の箇条書きで書き、2 段目以下に内容を書く（要約ルール 1.・3.）。**区分の見出しは消さず、並べ替えず、名前も変えない**。項目の無い区分は空のままにする
- 新モデルの週は、`## 主要な変更` の直下（最初の区分の見出しより上）に `> [!IMPORTANT]` のアラートで書く（要約ルール 1.）
- 末尾の `<!-- evidence: … -->` の記入欄に、取り上げた各項目（新モデルを含む）の根拠を `<バージョン> | <短い名前>` で 1 行ずつ書く。**1 項目にバージョンが複数あれば、行を足してよい**
- 項目の事実（数値・プラン・OS・提供段階・名前）は、すべて根拠のバージョンの changelog の行にあるものだけを書く。**書いたら、その語を `$W/extract.md` で Grep して実在を確かめる**
- 新モデルの価格は「100 万トークンあたり N ドル／M ドル」と書く（`$` は使わない）
- 書き終えたら、要約ルール 8.「書き終えたときのセルフチェック」を全項目確かめる。特に、**各項目が changelog の変更区分のいずれに当たる内容かが明確な記載になっているか**（要約ルール 3.3・4.）

### 5. 項目の無い区分の見出しを消す

```
python .claude/skills/update-weekly-doc-summary/scripts/render_weekly.py prune --draft work/weekly-summary-bot/draft.md
```

項目の無い `### <区分>` を見出しごと消し、テンプレートの案内コメント（`<!-- guide: … -->`）を外す。何度実行してもよい。

### 6. 機械検査

```
python .claude/skills/update-weekly-doc-summary/scripts/render_weekly.py check --window work/weekly-summary-bot/window.json --draft work/weekly-summary-bot/draft.md
```

`"ok": false` なら `errors` を直し、手順 5 からやり直す。検査するのは、区分の見出しの名前と順、項目の形、機能領域の語彙、項目名の句点、件数、evidence、`$`、「です・ます」、skill / hook / plugin・α / β・「版」の表記。

### 7. 第三者レビュー（`--automated` では必須。**整形の前に行う**）

`weekly-summary-reviewer` Agent を起動し、次を渡す:

- `WINDOW` = `work/weekly-summary-bot/window.json`
- `DRAFT` = `work/weekly-summary-bot/draft.md`
- `EXTRACT` = `work/weekly-summary-bot/extract.md`

`FAIL` なら指摘を直し、手順 5 からやり直す。**最大 3 回**で `PASS` にならなければ、整形せずに終了する（`--automated` では失敗として報告する）。修正の際も、書き足した語は `$W/extract.md` で Grep して裏を取る（修正で足した文が次の FAIL を生みやすい）。

`PASS` になったら、レビュアーの出力の `VERDICT:` の行をそのまま `$W/review-verdict.txt` に Write で書く（ラッパーはこのファイルが `VERDICT: PASS` で始まることを確かめてから commit する）。

### 8. 整形

```
python .claude/skills/update-weekly-doc-summary/scripts/render_weekly.py render --window work/weekly-summary-bot/window.json --draft work/weekly-summary-bot/draft.md
```

`render` は、検査に通らない下書きは整形しない。通れば、既存の `weekly.md` を `archives/weekly/<WeekNN-日曜>.md` へ退避してから新しい `weekly.md` を書き、evidence をフッタへ移し、末尾に「過去の週」の一覧を作り直す。同じ週の `weekly.md` が既にあれば、退避せずに置き換える。`weekly.md` より古い週を作り直したときは、`weekly.md` は動かさずにアーカイブへ直接書く。

### 9. 終了

commit・push はしない（ラッパー、または手動なら人が行う）。最後に、対象週・対象バージョンの範囲・取り上げた項目の機能領域・レビュー結果を 1〜3 行で報告する。
