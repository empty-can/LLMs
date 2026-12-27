---
作成日: 2026-12-28
対象週: Week 52（2026年12月20日〜2026年12月26日）
対象リリース: '[v2.1.354](https://code.claude.com/docs/en/changelog#2-1-354) 〜 [v2.1.358](https://code.claude.com/docs/en/changelog#2-1-358)'
出典: '[Claude Code changelog](https://code.claude.com/docs/en/changelog)'
---

# Claude Code 週次サマリ: Week 52（2026年12月20日〜2026年12月26日）

> [!NOTE]
> 本サマリは、[Claude Code changelog](https://code.claude.com/docs/en/changelog) から独自にまとめたものです。
> また、[Desktop アプリ（Claude Code デスクトップ版）](https://code.claude.com/docs/ja/desktop-quickstart)単独の更新は Claude Code changelog に記載されないため含みません。

## 主要な変更

> [!IMPORTANT]
> **Claude Opus 5.6・Claude Sonnet 5.6** が加わり、ほとんどのプランとプロバイダーで、それぞれ既定の Opus モデルと既定の Sonnet モデルになる。
>
> - Claude Opus 5.6（`claude-opus-5-6`）: コンテキストは 1M、価格は 100 万トークンあたり 4 ドル／20 ドル
> - Claude Sonnet 5.6（`claude-sonnet-5-6`）: コンテキストは 1M、価格は 100 万トークンあたり 2 ドル／10 ドル

### 追加

- [MCP] コネクタとのファイル転送機能の追加
  - ローカルのファイルを、ファイル転送に対応するコネクタへ送信できる。
    - コネクタごとに、最初のファイルを送る前に Claude が確認する。
  - コネクタが提供するファイルを保存できる。
    - 保存先は `~/.claude/projects` の下の `connector-downloads`
  - 送信と保存に共通の条件
    - 使える環境（`-p` は対象外）
      - ターミナル
      - VS Code
      - デスクトップアプリ
    - Team・Enterprise プランでは、オーナーが File transfers を有効にする必要がある。
- [Sandbox, Permissions] 新しい設定 `sandbox.filesystem.ask`
  - サンドボックス内のコマンドが、確認のプロンプトで許可されるまで開けないパスを指定できる。
- [Terminal UI] フルスクリーン表示でのマウスによる横スクロールの追加
  - フルスクリーン表示で、次のものをマウスで横にスクロールできる。
    - 幅の広い表
    - 幅の広いコードブロック
  - サードパーティーのプロバイダーは対象外
  - 横スクロールの代わりに折り返して表示する設定は `CLAUDE_CODE_HORIZONTAL_SCROLL=0`

### 仕様変更

- [Models] Opus 5.6・Sonnet 5.6 への移行に伴う、保存済みのモデルの選択・effort レベル・データ保持の扱いの変更
  - アカウントに保存した Opus 5.5・Sonnet 5.5 の選択が、5.6 に移る。
    - 設定に書いたモデル ID は変更なし
    - Opus 5.5 に戻すコマンドは `/model claude-opus-5-5`
    - Enterprise プランでは、Opus 5.6・Sonnet 5.6 は最初は無効で、管理者が有効にしてから移る。
  - Opus 5.6・Sonnet 5.6 の effort レベルは medium から始まる。
    - Opus 5.5・Sonnet 5.5 で保存した次の値は引き継がれない。
      - effort レベル（再設定は `/effort`）
      - 自動コンパクションのウィンドウ（再設定は `/autocompact`）
  - 既定の Opus モデルが、データ保持を必要とするモデルに変わる。
    - そのモデルでのゼロデータ保持が確認されている組織は対象外
    - Opus 5.5 のままにするための設定は `ANTHROPIC_DEFAULT_OPUS_MODEL`

## 過去の週

- [Week 51（2026年12月13日〜2026年12月19日）](./archives/weekly/Week51-2026-12-13.md)（独自作成） — 5 件: Auto mode, Permissions, MCP, Code review, Skills ほか
- [Week 50（2026年12月6日〜2026年12月12日）](./archives/weekly/Week50-2026-12-06.md)（独自作成） — 5 件: Workflows, Code Mode, Sandbox, Auto mode, Computer use
- [Week 49（2026年11月29日〜2026年12月5日）](./archives/weekly/Week49-2026-11-29.md)（独自作成） — 5 件: Plugins, MCP, CLI, Hooks, Code review ほか
- [Week 48（2026年11月22日〜2026年11月28日）](./archives/weekly/Week48-2026-11-22.md)（独自作成） — 1 件: Code Mode
- [Week 47（2026年11月15日〜2026年11月21日）](./archives/weekly/Week47-2026-11-15.md)（独自作成） — 2 件: Scheduled tasks, Code review
- [Week 46（2026年11月8日〜2026年11月14日）](./archives/weekly/Week46-2026-11-08.md)（独自作成）
- [Week 45（2026年11月1日〜2026年11月7日）](./archives/weekly/Week45-2026-11-01.md)（独自作成） — ターミナルでの MCP タスク
- [Week 44（2026年10月25日〜2026年10月31日）](./archives/weekly/Week44-2026-10-25.md)（独自作成） — `ultrathink`
- [Week 43（2026年10月18日〜2026年10月24日）](./archives/weekly/Week43-2026-10-18.md)（独自作成） — サードパーティーのプロバイダーで `/auto-mode-setup`
- [Week 42（2026年10月11日〜2026年10月17日）](./archives/weekly/Week42-2026-10-11.md)（独自作成） — アイドル時のコンパクション
- [Week 41（2026年10月4日〜2026年10月10日）](./archives/weekly/Week41-2026-10-04.md)（独自作成） — Claude Haiku 5.5
- [Week 40（2026年9月27日〜2026年10月3日）](./archives/weekly/Week40-2026-09-27.md)（独自作成） — Claude Sonnet 5.5
- [Week 39（2026年9月20日〜2026年9月26日）](./archives/weekly/Week39-2026-09-20.md)（独自作成） — Claude Opus 5.5
- [Week 38（2026年9月13日〜2026年9月19日）](./archives/weekly/Week38-2026-09-13.md)（独自作成） — claude.ai のスキルとプラグインの同期
- [Week 37（2026年9月6日〜2026年9月12日）](./archives/weekly/Week37-2026-09-06.md)（公式の翻訳） — `claude plugin eval`
- [Week 36（2026年8月30日〜2026年9月5日）](./archives/weekly/Week36-2026-08-30.md)（公式の翻訳） — Claude Fable 5.1
- [Week 35（2026年8月23日〜2026年8月29日）](./archives/weekly/Week35-2026-08-23.md)（公式の翻訳） — Desktop アプリでターミナルのセッションを再開
- [Week 34（2026年8月16日〜2026年8月22日）](./archives/weekly/Week34-2026-08-16.md)（公式の翻訳） — `/design`
- [Week 33（2026年8月9日〜2026年8月15日）](./archives/weekly/Week33-2026-08-09.md)（公式の翻訳） — Desktop で利用上限の後に自動で続行
- [Week 32（2026年8月2日〜2026年8月8日）](./archives/weekly/Week32-2026-08-02.md)（公式の翻訳） — セッション間メッセージ
- [Week 30（2026年7月19日〜2026年7月25日）](./archives/weekly/Week30-2026-07-19.md)（公式の翻訳） — Claude Opus 5
- [Week 29（2026年7月12日〜2026年7月18日）](./archives/weekly/Week29-2026-07-12.md)（公式の翻訳） — アーティファクトから MCP コネクタを呼び出す
- [Week 28（2026年7月5日〜2026年7月11日）](./archives/weekly/Week28-2026-07-05.md)（公式の翻訳） — Desktop のアプリ内ブラウザー
- [Week 27（2026年6月28日〜2026年7月4日）](./archives/weekly/Week27-2026-06-28.md)（公式の翻訳） — Claude Sonnet 5
- [Week 26（2026年6月21日〜2026年6月27日）](./archives/weekly/Week26-2026-06-21.md)（公式の翻訳） — `claude mcp login`
- [Week 25（2026年6月14日〜2026年6月20日）](./archives/weekly/Week25-2026-06-14.md)（公式の翻訳） — アーティファクト
- [Week 24（2026年6月7日〜2026年6月13日）](./archives/weekly/Week24-2026-06-07.md)（公式の翻訳） — `/cd`
- [Week 23（2026年5月31日〜2026年6月6日）](./archives/weekly/Week23-2026-05-31.md)（公式の翻訳） — Amazon Bedrock・Google Cloud の Agent Platform・Microsoft Foundry で auto モード
- [Week 22（2026年5月24日〜2026年5月30日）](./archives/weekly/Week22-2026-05-24.md)（公式の翻訳） — Claude Opus 4.8
- [Week 21（2026年5月17日〜2026年5月23日）](./archives/weekly/Week21-2026-05-17.md)（公式の翻訳） — Pro プランで auto モード
- [Week 20（2026年5月10日〜2026年5月16日）](./archives/weekly/Week20-2026-05-10.md)（公式の翻訳） — エージェントビュー
- [Week 19（2026年5月3日〜2026年5月9日）](./archives/weekly/Week19-2026-05-03.md)（公式の翻訳） — プラグインを `.zip` アーカイブと URL から読み込む
- [Week 18（2026年4月26日〜2026年5月2日）](./archives/weekly/Week18-2026-04-26.md)（公式の翻訳） — Git Bash なしの Windows
- [Week 17（2026年4月19日〜2026年4月25日）](./archives/weekly/Week17-2026-04-19.md)（公式の翻訳） — `/ultrareview`
- [Week 16（2026年4月12日〜2026年4月18日）](./archives/weekly/Week16-2026-04-12.md)（公式の翻訳） — Claude Opus 4.7
- [Week 15（2026年4月5日〜2026年4月11日）](./archives/weekly/Week15-2026-04-05.md)（公式の翻訳） — Ultraplan
- [Week 14（2026年3月29日〜2026年4月4日）](./archives/weekly/Week14-2026-03-29.md)（公式の翻訳） — computer use
- [Week 13（2026年3月22日〜2026年3月28日）](./archives/weekly/Week13-2026-03-22.md)（公式の翻訳） — auto モード

<!--
week: 52
iso_year: 2026
week_start: 2026-12-20
week_end: 2026-12-26
source: changelog
base_commit: 9cc27f0f376e7a9356340779bf43bba03236efda
head_commit: 9b42beb9787438b41ae9d45b9417a7cee70df499
generated_at: 2026-12-28T06:13:41+09:00
covered_versions: 2.1.354 2.1.355 2.1.356 2.1.357 2.1.358
evidence: 2.1.354 | Claude Opus 5.6
evidence: 2.1.354 | Claude Sonnet 5.6
evidence: 2.1.354 | sending local files to connectors
evidence: 2.1.354 | saving files that connectors offer
evidence: 2.1.354 | sandbox.filesystem.ask
evidence: 2.1.354 | horizontal scrolling with the mouse in fullscreen
evidence: 2.1.354 | saved Opus 5.5 and Sonnet 5.5 picks move to 5.6
evidence: 2.1.354 | effort starts at medium on Opus 5.6 and Sonnet 5.6
evidence: 2.1.354 | Opus 5.6 and Sonnet 5.6 are off at first on Enterprise plans
evidence: 2.1.354 | the default Opus requires data retention
-->
