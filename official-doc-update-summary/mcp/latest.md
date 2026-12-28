---
対象期間: 2026年12月26日 〜 2026年12月27日
作成日: 2026-12-27
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 1 回で、既存の 8 ページに変更がありました（大幅な更新 2 ページ、軽微な更新 6 ページ。新規ページはありません）。本文 `llms-full.txt` は追加 334 行・削除 155 行で、その大半は Build an MCP client の TypeScript のサンプルの書き直しです。

主要なものを以下に挙げます。

1. Build an MCP client の TypeScript のサンプルが、会話の保持、`stop_reason` の確認、任意の起動コマンドに対応した形に書き直された
2. 仕様 `2026-07-28` 版の Key Changes（変更の一覧）に、抜けていた 7 項目が加わり、既存の 5 項目の説明も改められた
3. 非推奨の HTTP+SSE トランスポートを削除できるようになる時期が、「2026年09月03日以降に公開される最初の改訂」と日付で示された
4. 仕様の Tools に、`tools/call` の応答が失われたときの再試行は、ツールの効果を繰り返すおそれがあるという注意が加わった
```

## ハイライト

1. [**Build an MCP client の TypeScript のサンプルが書き直された**](./latest-detail.md#1-build-an-mcp-client-の-typescript-のサンプルが書き直された):  
  続けて質問できるようになり、`stop_reason` を見て、途中で切れた返答や拒否を知らせる。サーバーはスクリプトのパスではなく起動コマンドで指定する。前提は Node.js 24 以上に。
2. [**仕様の Key Changes に 7 項目が加わった**](./latest-detail.md#2-仕様の-key-changes-に-7-項目が加わった):  
  前の版 `2025-11-25` からの変更の一覧に、SSE の応答ストリームを閉じるとリクエストが取り消されること、プロトコルエラーの HTTP ステータスコードなどが加わった。いずれも仕様の本文には以前から書かれていた内容。
3. [**HTTP+SSE トランスポートの最短の削除時期が日付で示された**](./latest-detail.md#3-httpsse-トランスポートの最短の削除時期が日付で示された):  
  「SEP-2596 が Final になってから 3 か月後」という書き方が、「2026年09月03日以降に公開される最初の改訂」に変わった。
4. [**ツールの呼び出しを再試行するときの注意が仕様に加わった**](./latest-detail.md#4-ツールの呼び出しを再試行するときの注意が仕様に加わった):  
  応答が失われてもツールは実行済みかもしれず、再び呼ぶと効果が繰り返されることがある。信頼するサーバーのツールなら、注釈の `readOnlyHint` と `idempotentHint` が判断の助けになる。

## 新規追加されたページ

*(新規追加されたページはありません)*

## 大幅に更新されたページ

- [**Build an MCP client**](./latest-detail.md#1-build-an-mcp-client) ([MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-client#creating-the-client-2)):  
  TypeScript のタブを、会話を保持し、`stop_reason` を確認し、起動コマンドでサーバーを指定する形に書き直した（追加 285 行・削除 143 行。詳細はハイライト 1 参照）。
- [**Key Changes**](./latest-detail.md#2-key-changes) ([MCP Docs](https://modelcontextprotocol.io/specification/2026-07-28/changelog#minor-changes)):  
  仕様 `2026-07-28` 版の変更の一覧に 7 項目を加え、既存の 5 項目の説明を改めた（追加 41 行・削除 9 行。詳細はハイライト 2 参照）。

## 軽微な更新

既存の 6 ページに次の変更がありました。どのページも変更は 1〜4 行です。

**機能改善**

- 仕様の Tools に、`tools/call` の応答が失われたときの再試行についての注意を追加（詳細はハイライト 4 参照） — [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#calling-tools)
- Deprecated Features で、HTTP+SSE トランスポートの最短の削除時期を日付で示し、非推奨に分類し直した根拠のリンク先を SEP-2596 の Transition の節に変更（詳細はハイライト 3 参照） — [Deprecated Features](https://modelcontextprotocol.io/specification/2026-07-28/deprecated#deprecated)
- 仕様の Elicitation の URL モードの流れの図で、再試行を受けたサーバーの動作の説明を変更。「リクエストが満たされるまで待つ必要があるかもしれない」から、「満たされるまで待つか、もう一度 `InputRequiredResult` を返してもよい」に — [Elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-flow)
- 仕様の Client Registration にあるクライアントのメタデータ文書の例に、`"application_type": "native"` を追加 — [Client Registration](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration#example-metadata-document)
- 認可のチュートリアルにある Client ID Metadata Documents の例にも、同じ `"application_type": "native"` を追加 — [Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#client-id-metadata-documents)

**その他**

- Extension Support Matrix の Platforms and gateways の表に Kody の行を追加。Events の列は「Poll, webhook」 — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#platforms-and-gateways)

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-26.md](./archives/latest/2026-12-26.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-26.md](./archives/latest-detail/2026-12-26.md)

<!--
base_commit: e6b888e30d8a83e1b8a1c1be373ee61db5b76380
head_commit: 0764477f0e3bcfcd0b3de03c85b18fe4f9ff861a
generated_at_full: 2026-12-28T15:24:41+09:00
-->
