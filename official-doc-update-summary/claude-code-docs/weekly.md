---
作成日: 2026-12-07
対象週: Week 49（2026年11月29日〜2026年12月5日）
対象リリース: '[v2.1.333](https://code.claude.com/docs/en/changelog#2-1-333) 〜 [v2.1.337](https://code.claude.com/docs/en/changelog#2-1-337)'
出典: '[Claude Code changelog](https://code.claude.com/docs/en/changelog)'
---

# Claude Code 週次サマリ: Week 49（2026年11月29日〜2026年12月5日）

> [!NOTE]
> 本サマリは、[Claude Code changelog](https://code.claude.com/docs/en/changelog) から独自にまとめたものです。
> また、[Desktop アプリ（Claude Code デスクトップ版）](https://code.claude.com/docs/ja/desktop-quickstart)単独の更新は Claude Code changelog に記載されないため含みません。

## 主要な変更

### 追加

- [Plugins] `/plugin install <git アドレス>` による plugin のインストール
  - ターミナルで git アドレスを入力または貼り付けて plugin をインストールし、すぐに使用可能に。
    - 指定できるアドレスの形
      - `git@`
      - `https://`
      - `owner/repo`
- [MCP, CLI] 新しいフラグ `claude mcp add --web`
  - リモートの MCP サーバーを、ターミナルから claude.ai のコネクタとして追加できる。
    - 対象は有料プラン
- [Hooks] 新しい hook イベント `Interrupt`
  - ターンが中断されたときに発火し、次のどれが止めたかを示す。
    - 人
    - 別のセッション
    - システム
- [Code review] `/code-review` での REVIEW.md への対応
  - ローカルのレビューが、次の REVIEW.md に従う。
    - リポジトリの既定のブランチのルートにある REVIEW.md
    - commit 済みの変更より上のフォルダーにある REVIEW.md

### 仕様変更

- [Context, Settings] auto-compact のモデルごとの自動設定値
  - 現行の 1M モデルの多くで、モデルごとの自動設定が 400K 近くに。
    - `-p` と SDK の実行も対象
    - 順次展開中
      - サードパーティーのプロバイダーを使う場合とテレメトリがオフの場合は適用済み
  - （追加）`/config` に Auto-compact window の行が加わり、`/autocompact` が設定するサイズを確認・変更できる。

## 過去の週

- [Week 48（2026年11月22日〜2026年11月28日）](./archives/weekly/Week48-2026-11-22.md)（独自作成） — MCP サーバーのスキル
- [Week 47（2026年11月15日〜2026年11月21日）](./archives/weekly/Week47-2026-11-15.md)（独自作成） — easel
- [Week 46（2026年11月8日〜2026年11月14日）](./archives/weekly/Week46-2026-11-08.md)（独自作成） — Claude Fable 5.2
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
week: 49
iso_year: 2026
week_start: 2026-11-29
week_end: 2026-12-05
source: changelog
base_commit: cd88de09f06e974f587aa1cc588ab04c4032c433
head_commit: 2b4d5eb1114728d989eb7ac32a2a7b1d54636105
generated_at: 2026-12-07T11:26:07+09:00
covered_versions: 2.1.333 2.1.334 2.1.335 2.1.336 2.1.337
evidence: 2.1.337 | /plugin install <git address>
evidence: 2.1.335 | claude mcp add --web
evidence: 2.1.335 | Interrupt hook event
evidence: 2.1.333 | /code-review root REVIEW.md
evidence: 2.1.334 | /code-review folder-level REVIEW.md
evidence: 2.1.334 | auto-compact per-model auto setting near 400K
evidence: 2.1.334 | /config Auto-compact window row
-->
