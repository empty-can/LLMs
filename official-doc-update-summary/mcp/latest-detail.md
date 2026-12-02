---
対象期間: 2026年11月28日 〜 2026年12月01日
作成日: 2026-12-01
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 3 回で、差分が出たのは最後の 1 回（2026年12月02日の実行分）の本文 `llms-full.txt` だけでした。変更は Extension Support Matrix の 1 ページで計 11 行（追加 7 行・削除 4 行）にとどまり、索引 `llms.txt` は変わっていません。中心は、拡張の対応表の Events の列で、対応するクライアントが増え、Partial の表記にどの配信モードに対応しているかが付くようになったことです。

主要なものを以下に挙げます。

1. Extension Support Matrix の対応表に、クライアント Eve・Hermes Agent・OpenClaw の 3 行が加わり、いずれも Events が Partial (webhook) とされた（クライアントは 18 から 21 に）
2. 同じ表で、fast-agent の Events の空だったセルに Partial (poll, push) が入った
3. Events の列の Partial の表記に配信モードが付き（ChatGPT は Partial (webhook)、OpenCode は Partial (push)）、表の後の注記もそれに合わせて書き換えられた
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**拡張の対応表に Eve・Hermes Agent・OpenClaw の 3 クライアントが加わった**](#1-拡張の対応表に-evehermes-agentopenclaw-の-3-クライアントが加わった):  
  Extension Support Matrix の Support matrix の表で、OpenCode の行の後に Eve・Hermes Agent・OpenClaw の 3 行が加わった。3 行とも Events の列が `Partial (webhook)` で、クライアントの行は 18 から 21 になった。
2. [**fast-agent の Events の対応が表に載った**](#2-fast-agent-の-events-の対応が表に載った):  
  同じ表の fast-agent の行で、空だった Events のセルに `Partial (poll, push)` が入り、fast-agent のリポジトリの `docs/docs/mcp/events.md` へのリンクが付いた。Skills の列の `Partial` は変わっていない。
3. [**Events の Partial の表記に配信モードが付き注記も書き換えられた**](#3-events-の-partial-の表記に配信モードが付き注記も書き換えられた):  
  Events の列の `Partial` が、ChatGPT は `Partial (webhook)`、OpenCode は `Partial (push)` になった。表の後の注記も、ChatGPT と OpenCode を名指しして配信モードを説明する書き方から、「Partial は poll・push・webhook のうちクライアントが対応する配信モードを示す」という書き方に変わった。
<!-- light:highlight-list:end -->

## 1. 拡張の対応表に Eve・Hermes Agent・OpenClaw の 3 クライアントが加わった

今回の対象期間には 3 回の取り込み（2026年11月30日・12月01日・12月02日の実行分）がありましたが、MCP の入力ファイルに差分が出たのは 12月02日の実行分だけで、差分があったのは本文 `llms-full.txt` だけでした（追加 7 行・削除 4 行）。総行数は 47,992 行から 47,995 行になり、収録ページ数（165 件。`examples` が 2 回収録されているため、URL としては 164 件）は変わっていません。索引 `llms.txt` には差分がありません（エントリ 366 件のまま）。変更のあったページは Extension Support Matrix の 1 件だけで（64 行から 67 行。行数はページのタイトルの行（`# `）から次のページの直前までを数えたもの）、50 行未満の変更なので軽微な更新に当たります。

| 変更 | 追加 | 削除 | 該当 |
|---|---|---|---|
| Eve・Hermes Agent・OpenClaw の行の追加 | 3 | 0 | このハイライト |
| fast-agent の行の Events のセル | 1 | 1 | ハイライト 2 |
| ChatGPT と OpenCode の行の Events のセルの表記 | 2 | 2 | ハイライト 3 |
| 表の後の注記（Events の Partial の意味） | 1 | 1 | ハイライト 3 |
| 計 | 7 | 4 | |

Support matrix の表で、OpenCode の行の後（表の末尾）に次の 3 行が加わりました。

| クライアント（リンク先） | Events の列（リンク先） |
|---|---|
| Eve（`https://github.com/vercel/eve`） | `Partial (webhook)`（`https://github.com/vercel/eve/blob/main/docs/connections/mcp.mdx`） |
| Hermes Agent（`https://github.com/NousResearch/hermes-agent`） | `Partial (webhook)`（`https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp`） |
| OpenClaw（`https://github.com/openclaw/openclaw`） | `Partial (webhook)`（`https://docs.openclaw.ai/automation/mcp-events`） |

3 行とも、Events 以外の列（MCP Apps・OAuth Client Credentials・Enterprise Auth・Skills・Tasks）のセルは空です。クライアントの行は 18 から 21 になり、Events の列に Partial が付いている行は、ハイライト 2 の fast-agent と合わせて 2 行から 6 行になりました。`llms-full.txt` でこの 3 つのクライアントに触れているのは、この表の各 1 行だけです。

なお、2026年10月20日のサマリで書いたとおり、`llms-full.txt` の書式が変わってから、この表では対応を示すチェックマークが出力されていません。そのため、空のセルが非対応を意味するとは限らず、新しい 3 行が Events 以外の拡張に対応しているかどうかは `llms-full.txt` からは読み取れません。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

## 2. fast-agent の Events の対応が表に載った

Support matrix の表の fast-agent の行で、Events の列のセルが空から `Partial (poll, push)` に変わりました（追加 1 行・削除 1 行。行がまるごと置き換わった形です）。リンク先は fast-agent のリポジトリの `https://github.com/evalstate/fast-agent/blob/main/docs/docs/mcp/events.md` です。この行の Skills の列の `Partial`（リンク先 `docs/docs/mcp/skills-over-mcp.md`）は変わっていません。

ハイライト 3 で述べる新しい注記の書き方に従えば、fast-agent は poll・push・webhook の 3 つの配信モードのうち poll と push に対応している、という意味になります。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

## 3. Events の Partial の表記に配信モードが付き注記も書き換えられた

Support matrix の表の Events の列で、既にあった 2 つの `Partial` に配信モードが添えられました。リンク先は変わっていません。

| クライアント | 旧 | 新 |
|---|---|---|
| ChatGPT | `Partial` | `Partial (webhook)` |
| OpenCode | `Partial` | `Partial (push)` |

あわせて、表の後の 1 つめの注記が次のように書き換えられました。

| | 原文 |
|---|---|
| 旧 | Events support marked **Partial** means only some delivery modes: webhook only for ChatGPT, and push only for OpenCode. Clients marked with a check support poll, push and webhook delivery. |
| 新 | Events support marked **Partial** names the delivery modes the client supports out of poll, push and webhook. Clients marked with a check support all three. |

これまでは「Partial は一部の配信モードだけに対応することを意味し、ChatGPT は webhook のみ、OpenCode は push のみ」とクライアントを名指しで説明していましたが、新しい注記では「Partial は poll・push・webhook のうちクライアントが対応する配信モードを示す」という一般的な説明になり、各クライアントの配信モードは表のセルの括弧書きで示す形になりました。チェックの付いたクライアントについての文も「poll・push・webhook の配信に対応する」から「3 つすべてに対応する」に言い換えられていますが、意味は変わっていません。注記の 3 文目（多くの実装は SEP-3415 が Final になる前のもので、ドラフトの仕様に沿っているという文）と、2 つめの注記（認可の拡張の対応状況）は変わっていません。Extension overview の表と、Adding extension support to your client の節にも差分はありません。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

## 新規追加されたページ

<!-- light:new-pages:start -->
今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更は Extension Support Matrix の 1 ページで計 11 行（追加 7 行・削除 4 行）にとどまり、軽微な更新に当たります（ハイライト 1 参照）。
<!-- light:updated-pages:end -->

## 軽微な更新

<!-- light:minor-updates:start -->
今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 1 ページ（Extension Support Matrix）に次の変更がありました。

**機能改善**

- Extension Support Matrix の Support matrix の表に、クライアント Eve・Hermes Agent・OpenClaw の行を追加し（いずれも Events が `Partial (webhook)`）、クライアントは 21 になった（詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- 同じ表の fast-agent の行で、Events のセルに `Partial (poll, push)` を追加（詳細はハイライト 2 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- 同じ表の Events の列で、ChatGPT を `Partial (webhook)`、OpenCode を `Partial (push)` とし、Partial に配信モードを添える表記に変更（詳細はハイライト 3 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- 表の後の注記を、Partial は poll・push・webhook のうちクライアントが対応する配信モードを示す、という説明に書き換え（詳細はハイライト 3 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-28.md](./archives/latest/2026-11-28.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-28.md](./archives/latest-detail/2026-11-28.md)

<!--
base_commit: ef46fc878d90bcf80f2466fa6ac81d358e6c2d2d
head_commit: 702e489cc649cb000ce9355e9f5015c983722355
generated_at_full: 2026-12-02T15:23:46+09:00
-->
