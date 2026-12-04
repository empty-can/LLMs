---
対象期間: 2026年12月02日 〜 2026年12月03日
作成日: 2026-12-03
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 1 回（2026年12月04日の実行分）で、差分が出たのは本文 `llms-full.txt` だけでした。変更は 2 ページで計 40 行（追加 34 行・削除 6 行）にとどまり、索引 `llms.txt` は変わっていません。中心は、認可のチュートリアル Understanding Authorization in MCP の Opaque Tokens の節が書き直され、不透明トークンの検証方法・イントロスペクションの応答の検査条件・失敗時の応答・SDK ごとの実装方法が具体的になったことです。Extension Support Matrix には agentgateway の行が加わりました。

主要なものを以下に挙げます。

1. 不透明トークンの検証は、認可サーバーの SDK や検証 API があればそれを使い、イントロスペクションはその代わりの手段という位置づけになった
2. イントロスペクションの応答で確かめる項目（`active`・`aud`・`exp`）が表にまとめられ、スコープが足りないだけのトークンは拒否せず SDK に渡す（`403` になる）ことが明記された
3. イントロスペクションが失敗したときは `5xx` で応答することと、TypeScript・Python・C# それぞれの実装方法（C# は `AddOAuth2Introspection`）が書き加えられた
4. Extension Support Matrix の Platforms and gateways の表に agentgateway が加わり、クライアントは 22 になった
```

## ハイライト

1. [**不透明トークンの検証は認可サーバーの SDK・検証 API が第一の手段に**](./latest-detail.md#1-不透明トークンの検証は認可サーバーの-sdk検証-api-が第一の手段に):  
  Understanding Authorization in MCP の Opaque Tokens の節の冒頭が、「JWT を検証する代わりにトークンイントロスペクションのエンドポイントを使う」から「認可サーバーに SDK や検証 API があればそれを使う。イントロスペクションに対応していれば、メタデータの `introspection_endpoint` にエンドポイントが載っている」に変わった。認可サーバーを選ぶときの確認項目（Token format）も、JWT でない場合の手段を「ベンダーの SDK やイントロスペクションのエンドポイントなど、トークンを検証する別の方法」に広げた。
2. [**イントロスペクションの応答の検査条件が表にまとまり、スコープ不足は拒否しないと明記**](./latest-detail.md#2-イントロスペクションの応答の検査条件が表にまとまりスコープ不足は拒否しないと明記):  
  応答の `active` が `true`、`aud` があって想定する audience を含む、`exp` が将来の時刻、の 3 つをすべて満たさなければトークンを拒否する、という表が加わった。スコープが足りないだけのトークンは拒否せず、`scope` の値を SDK に渡して `403` のチャレンジを返させる（拒否すると `401` になる）ことと、`aud` に加えて `exp` が無い応答も拒否することが書かれた。
3. [**イントロスペクション失敗時の応答と、SDK ごとの実装方法が具体的になった**](./latest-detail.md#3-イントロスペクション失敗時の応答とsdk-ごとの実装方法が具体的になった):  
  エンドポイントに届かないかエラーが返ったときはクライアントに `5xx` で応答する（`401` はユーザーの再ログインを招く）と書かれた。TypeScript・Python では verifier の中で `aud` を確かめてから `resource` を返し、失敗時は例外を投げる。C# では認可サーバーの ASP.NET Core ライブラリか、`Duende.AspNetCore.Authentication.OAuth2Introspection` パッケージの `AddOAuth2Introspection` を使い、その注意点 3 つが箇条書きで加わった。
4. [**Extension Support Matrix に agentgateway が加わった**](./latest-detail.md#4-extension-support-matrix-に-agentgateway-が加わった):  
  Support matrix の Platforms and gateways の表で、Archestra.AI の次に agentgateway の行が加わった。この表のクライアントは 2 つ、4 つの表の合計は 21 から 22 になった。agentgateway の行のセルはすべて空。

## 新規追加されたページ

今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。

## 大幅に更新されたページ

今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更が最も多かった Understanding Authorization in MCP も計 39 行（追加 33 行・削除 6 行）で、軽微な更新に当たります（ハイライト 1〜3 参照）。

## 軽微な更新

今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 2 ページ（Understanding Authorization in MCP・Extension Support Matrix）に次の変更がありました。

**機能改善**

- Opaque Tokens の節の冒頭を、認可サーバーの SDK や検証 API があればそれを使い、イントロスペクションは対応している場合に使う、という書き方に変更（詳細はハイライト 1 参照） — [Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#opaque-tokens)
- 認可サーバーを選ぶ前の確認項目 Token format で、JWT でない場合の手段を「ベンダーの SDK やイントロスペクションのエンドポイントなど、トークンを検証する別の方法」に拡張（詳細はハイライト 1 参照） — [Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#choosing-an-authorization-server)
- イントロスペクションの応答で確かめる `active`・`aud`・`exp` の条件を表にまとめ、`exp` が無い応答も拒否の対象に追加（詳細はハイライト 2 参照） — [Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#opaque-tokens)
- スコープが足りないだけのトークンは拒否せず、`scope` の値を SDK に渡して `403` のチャレンジを返させる、という指示を追加（詳細はハイライト 2 参照） — [Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#opaque-tokens)
- イントロスペクションが失敗したときはクライアントに `5xx` で応答する（イントロスペクションのエンドポイントの `401` も含む）と明記（詳細はハイライト 3 参照） — [Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#opaque-tokens)
- TypeScript・Python の verifier での実装方法と、C# で `AddOAuth2Introspection` を使う場合の注意点 3 つを追加（詳細はハイライト 3 参照） — [Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#opaque-tokens)
- Support matrix の Platforms and gateways の表に agentgateway の行を追加し、クライアントは 22 になった（詳細はハイライト 4 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#platforms-and-gateways)

**その他**

- Opaque Tokens の節から、HTTP Basic 認証でクライアント ID とシークレットをフォームエンコードする指示と、サーバーの資格情報をシークレットマネージャーに保管する指示を削除（詳細はハイライト 2・3 参照） — [Understanding Authorization in MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#opaque-tokens)

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-02.md](./archives/latest/2026-12-02.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-02.md](./archives/latest-detail/2026-12-02.md)

<!--
base_commit: a1dc6b09cf265066de9db2b95192b79f3a9be646
head_commit: 01cca93b9814f8c517ac6b36da9437d1b1e2ee64
generated_at_full: 2026-12-04T15:19:54+09:00
-->
