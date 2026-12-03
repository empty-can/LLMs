---
対象期間: 2026年12月01日 〜 2026年12月02日
作成日: 2026-12-02
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 1 回（2026年12月03日の実行分）で、差分が出たのは本文 `llms-full.txt` だけでした。変更は前回に続いて Extension Support Matrix の 1 ページで計 49 行（追加 37 行・削除 12 行）にとどまり、索引 `llms.txt` は変わっていません。中心は、21 のクライアントを 1 つにまとめていた対応表が用途別の 4 つの表に分かれたことと、Events の列の表記が「Partial (配信モード)」から配信モード名だけに変わったことです。

主要なものを以下に挙げます。

1. Extension Support Matrix の Support matrix の表が、Host applications・Developer tools・Frameworks and SDKs・Platforms and gateways の 4 つの小見出しの表に分かれ、21 のクライアントが 13・4・3・1 に振り分けられた
2. Events の列のセルが `Partial (webhook)` などの書き方から `Webhook`・`Push`・`Poll, push` のように配信モード名だけを書く形に変わった
3. 表の後の注記が、配信モードを書いた Events のセルは「そのモードだけに対応する」ことを示す、という書き方に改められた
```

## ハイライト

1. [**対応表が用途別の 4 つの表に分かれた**](./latest-detail.md#1-対応表が用途別の-4-つの表に分かれた):  
  Extension Support Matrix の Support matrix の表が、Host applications（13 クライアント）・Developer tools（4）・Frameworks and SDKs（3）・Platforms and gateways（1）の 4 つの小見出しの表に分かれた。各小見出しの下に 1 文の説明が付き、列見出しの `OAuth Client Credentials` は `Client Credentials` に縮められた。クライアントの数（21）は変わっていない。
2. [**Events の列が配信モード名だけを書く形になった**](./latest-detail.md#2-events-の列が配信モード名だけを書く形になった):  
  Events の列のセルから `Partial` の語が外れ、ChatGPT・Hermes Agent・OpenClaw・Eve は `Webhook`、OpenCode は `Push`、fast-agent は `Poll, push` になった。リンク先はいずれも変わっていない。
3. [**Events の注記が「書かれたモードだけに対応」という説明に改められた**](./latest-detail.md#3-events-の注記が書かれたモードだけに対応という説明に改められた):  
  表の後の注記の 1 文目が、「Partial と付いた Events は対応する配信モードを示す」から「配信モードを書いた Events のセルは、poll・push・webhook のうちそのモードだけに対応することを示す」に書き換えられた。

## 新規追加されたページ

今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。

## 大幅に更新されたページ

今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更は Extension Support Matrix の 1 ページで計 49 行（追加 37 行・削除 12 行）にとどまり、軽微な更新に当たります（ハイライト 1 参照）。

## 軽微な更新

今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 1 ページ（Extension Support Matrix）に次の変更がありました。

**機能改善**

- Support matrix の表を、Host applications・Developer tools・Frameworks and SDKs・Platforms and gateways の 4 つの小見出しの表に分け、各小見出しに 1 文の説明を追加（詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- Events の列のセルを、`Partial (…)` から `Webhook`・`Push`・`Poll, push` のように配信モード名だけを書く形に変更（詳細はハイライト 2 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- 表の後の注記を、配信モードを書いた Events のセルはそのモードだけに対応することを示す、という説明に書き換え（詳細はハイライト 3 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

**その他**

- 表の列見出しの `OAuth Client Credentials` を `Client Credentials` に短縮（リンク先は同じ。詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-01.md](./archives/latest/2026-12-01.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-01.md](./archives/latest-detail/2026-12-01.md)

<!--
base_commit: 702e489cc649cb000ce9355e9f5015c983722355
head_commit: a1dc6b09cf265066de9db2b95192b79f3a9be646
generated_at_full: 2026-12-03T15:17:03+09:00
-->
