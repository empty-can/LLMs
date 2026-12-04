---
対象期間: 2026年12月02日 〜 2026年12月03日
作成日: 2026-12-03
---

# MCP 公式ドキュメント更新サマリ - 詳細版

<!-- light:summary:start -->
```markdown
今回の対象期間の取り込みは 1 回（2026年12月04日の実行分）で、差分が出たのは本文 `llms-full.txt` だけでした。変更は 2 ページで計 40 行（追加 34 行・削除 6 行）にとどまり、索引 `llms.txt` は変わっていません。中心は、認可のチュートリアル Understanding Authorization in MCP の Opaque Tokens の節が書き直され、不透明トークンの検証方法・イントロスペクションの応答の検査条件・失敗時の応答・SDK ごとの実装方法が具体的になったことです。Extension Support Matrix には agentgateway の行が加わりました。

主要なものを以下に挙げます。

1. 不透明トークンの検証は、認可サーバーの SDK や検証 API があればそれを使い、イントロスペクションはその代わりの手段という位置づけになった
2. イントロスペクションの応答で確かめる項目（`active`・`aud`・`exp`）が表にまとめられ、スコープが足りないだけのトークンは拒否せず SDK に渡す（`403` になる）ことが明記された
3. イントロスペクションが失敗したときは `5xx` で応答することと、TypeScript・Python・C# それぞれの実装方法（C# は `AddOAuth2Introspection`）が書き加えられた
4. Extension Support Matrix の Platforms and gateways の表に agentgateway が加わり、クライアントは 22 になった
```
<!-- light:summary:end -->

## ハイライト

<!-- light:highlight-list:start -->
1. [**不透明トークンの検証は認可サーバーの SDK・検証 API が第一の手段に**](#1-不透明トークンの検証は認可サーバーの-sdk検証-api-が第一の手段に):  
  Understanding Authorization in MCP の Opaque Tokens の節の冒頭が、「JWT を検証する代わりにトークンイントロスペクションのエンドポイントを使う」から「認可サーバーに SDK や検証 API があればそれを使う。イントロスペクションに対応していれば、メタデータの `introspection_endpoint` にエンドポイントが載っている」に変わった。認可サーバーを選ぶときの確認項目（Token format）も、JWT でない場合の手段を「ベンダーの SDK やイントロスペクションのエンドポイントなど、トークンを検証する別の方法」に広げた。
2. [**イントロスペクションの応答の検査条件が表にまとまり、スコープ不足は拒否しないと明記**](#2-イントロスペクションの応答の検査条件が表にまとまりスコープ不足は拒否しないと明記):  
  応答の `active` が `true`、`aud` があって想定する audience を含む、`exp` が将来の時刻、の 3 つをすべて満たさなければトークンを拒否する、という表が加わった。スコープが足りないだけのトークンは拒否せず、`scope` の値を SDK に渡して `403` のチャレンジを返させる（拒否すると `401` になる）ことと、`aud` に加えて `exp` が無い応答も拒否することが書かれた。
3. [**イントロスペクション失敗時の応答と、SDK ごとの実装方法が具体的になった**](#3-イントロスペクション失敗時の応答とsdk-ごとの実装方法が具体的になった):  
  エンドポイントに届かないかエラーが返ったときはクライアントに `5xx` で応答する（`401` はユーザーの再ログインを招く）と書かれた。TypeScript・Python では verifier の中で `aud` を確かめてから `resource` を返し、失敗時は例外を投げる。C# では認可サーバーの ASP.NET Core ライブラリか、`Duende.AspNetCore.Authentication.OAuth2Introspection` パッケージの `AddOAuth2Introspection` を使い、その注意点 3 つが箇条書きで加わった。
4. [**Extension Support Matrix に agentgateway が加わった**](#4-extension-support-matrix-に-agentgateway-が加わった):  
  Support matrix の Platforms and gateways の表で、Archestra.AI の次に agentgateway の行が加わった。この表のクライアントは 2 つ、4 つの表の合計は 21 から 22 になった。agentgateway の行のセルはすべて空。
<!-- light:highlight-list:end -->

## 1. 不透明トークンの検証は認可サーバーの SDK・検証 API が第一の手段に

今回の対象期間の取り込みは 2026年12月04日の実行分の 1 回で、MCP の入力ファイルのうち差分があったのは本文 `llms-full.txt` だけでした（追加 34 行・削除 6 行）。総行数は 48,020 行から 48,048 行になり、収録ページ数（165 件。`examples` が 2 回収録されているため、URL としては 164 件）は変わっていません。索引 `llms.txt` には差分がありません（エントリ 366 件のまま）。変更のあったページは次の 2 件で、どちらも変更は 50 行未満なので、軽微な更新に当たります（行数はページのタイトルの行（`# `）から次のページの直前までを数えたもの）。

| ページ | 行数 | 追加 | 削除 | 該当 |
|---|---|---|---|---|
| Understanding Authorization in MCP | 787 行 → 814 行 | 33 | 6 | ハイライト 1〜3 |
| Extension Support Matrix | 92 行 → 93 行 | 1 | 0 | ハイライト 4 |
| 計 | | 34 | 6 | |

Understanding Authorization in MCP の Opaque Tokens の節（認可サーバーが JWT ではなく不透明なトークンを発行する場合の検証方法）が書き直されました。節の冒頭の文は次のように変わっています。

| | 原文 |
|---|---|
| 旧 | If your authorization server issues opaque tokens, use its token introspection endpoint instead of validating a JWT. Its URL is the `introspection_endpoint` value in the metadata. |
| 新 | If your authorization server issues opaque tokens, use its SDK or validation API if it has one. If it supports token introspection, its metadata lists the endpoint as `introspection_endpoint`. |

これまではイントロスペクションのエンドポイントを使うことが前提でしたが、認可サーバーに SDK や検証 API があればまずそれを使い、イントロスペクションは対応している場合に使う手段、という書き方になりました。

これに合わせて、Choosing an Authorization Server の節にある、認可サーバーを選ぶ前の確認項目の Token format も書き換えられました。「以下の例は署名付きの JWT アクセストークンを前提とする。そうでなければイントロスペクションのエンドポイントが必要」が、「…そうでなければ、ベンダーの SDK やイントロスペクションのエンドポイントなど、トークンを検証する別の方法が必要」になっています。

- [Understanding Authorization in MCP - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#opaque-tokens)
- [Understanding Authorization in MCP - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#choosing-an-authorization-server)

## 2. イントロスペクションの応答の検査条件が表にまとまり、スコープ不足は拒否しないと明記

Opaque Tokens の節で、イントロスペクションの応答をどう扱うかが、地の文から表と注記に整理されました。

トークンを受け付けるには、応答が次の 3 つをすべて満たす必要があります。満たさなければトークンを拒否します。

| フィールド | 条件 |
|---|---|
| `active` | `true` であること |
| `aud` | 存在し、想定する audience（通常は MCP サーバーの URL）を含むこと |
| `exp` | 将来の時刻であること |

前回までの記述との違いは次のとおりです。

- **スコープ不足は拒否しない**: スコープが足りないだけのトークンは拒否せず、`scope` の値を SDK に渡す、という指示が新たに加わりました。SDK はスコープ不足に `403` のチャレンジで応答するので、クライアントはそのスコープを要求し直せます。トークンを拒否してしまうと `401` になります。前回までは「`scope` と `exp` も確認する」とだけ書かれていました。
- **`exp` が無い応答も拒否**: 注記で、RFC 7662 では `aud`・`scope`・`exp` は省略可能なので、認可サーバーがこれらを返すか確かめ、返さないものは有効にするよう求めています。拒否の対象は、前回の「`aud` が無いトークン」から「`aud` か `exp` が無いトークン」に広がりました。
- **イントロスペクション用の資格情報**: MCP サーバーには、自分宛てに発行されたトークンをイントロスペクトする権限を持つ、認可サーバー上の自前の資格情報が必要だ、という説明は注記に移りました。権限が無いと、認可サーバーはエラーを返さずに有効なトークンを inactive と報告することがある、と書かれています。前回の「HTTP Basic 認証を使う場合は、クライアント ID とシークレットを先にフォームエンコードする」という文は、このページからなくなりました。

- [Understanding Authorization in MCP - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#opaque-tokens)

## 3. イントロスペクション失敗時の応答と、SDK ごとの実装方法が具体的になった

前回は「エンドポイントに届かないかエラーのステータスを返したときは、`401` であっても障害として扱う」とだけ書かれていた箇所が、具体的な応答の指示になりました。イントロスペクションのエンドポイントに届かないかエラーが返ったときは、クライアントに `5xx` で応答します。`401` を返すとクライアントはユーザーにもう一度サインインさせてしまうためです。イントロスペクションのエンドポイントが返す `401` も同じ扱いで、これは認可サーバーが MCP サーバーの資格情報を拒否したことを意味する、と説明されています。

トークンや結果をキャッシュする場合の注意（トークンを暗号化し、各エントリはトークンの有効期限までに消す）は変わっていませんが、続いていた「サーバーの資格情報はシークレットマネージャーに保管する」という文は、このページからなくなりました。

SDK ごとの実装方法も、前回の 1 文（「TypeScript と Python では verifier の中で呼び出す。C# では `AddJwtBearer` をイントロスペクションに対応した認証ハンドラーに置き換える」）から詳しくなりました。

**TypeScript・Python**: verifier の中でトークンを検証します。前の例のように `expectedResource`（TypeScript）や `validate_token_resource`（Python）を設定していると、SDK は verifier が返す `resource` の値をサーバーの URL と比べますが、トークンの audience は確かめません。そのため、`resource` を返す前に `aud` を確かめます。イントロスペクションが失敗したら verifier から例外を投げると、クライアントには `5xx` が返ります。TypeScript では `OAuthError` ではないエラーを投げ、Python では `None` を返す代わりに例外を送出します。

**C#**: 認可サーバーに ASP.NET Core 用のライブラリがあれば、`AddJwtBearer` の代わりにそれを使います。無ければ、認可サーバーがイントロスペクションに対応している場合に、[`Duende.AspNetCore.Authentication.OAuth2Introspection`](https://www.nuget.org/packages/Duende.AspNetCore.Authentication.OAuth2Introspection) パッケージの `AddOAuth2Introspection` を使います。このハンドラーについて、次の 3 点が挙げられています。

- `aud` はハンドラーが検証しないので、`OnTokenValidated` イベントで確かめる
- ハンドラーはイントロスペクションの失敗にも、inactive なトークンと同じく `401` で応答する。`OnAuthenticationFailed` で `context.Error` を確かめ、トークンが inactive な場合以外は例外を投げて、クライアントに `500` が返るようにする
- ハンドラーには `OnChallenge` と `OnForbidden` のイベントが無く、その `401` には `WWW-Authenticate` ヘッダーが付かない。`401` と `403` のチャレンジは `IAuthorizationMiddlewareResultHandler` など別の場所で書く

- [Understanding Authorization in MCP - MCP Docs](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/authorization#opaque-tokens)

## 4. Extension Support Matrix に agentgateway が加わった

Extension Support Matrix の Support matrix で、前回 4 つに分かれた表のうち Platforms and gateways（MCP クライアントとサーバーの間の接続を管理・中継するプラットフォーム）の表に、Archestra.AI の次の行として [agentgateway](https://agentgateway.dev/) が加わりました。この表のクライアントは 1 つから 2 つに、4 つの表の合計は 21 から 22 になりました。ほかの表・列見出し・表の後の注記に変更はありません。

agentgateway の行は 6 つの列（MCP Apps・Client Credentials・Enterprise Auth・Skills・Tasks・Events）のセルがすべて空です。ただし、2026年10月20日のサマリで書いたとおり、`llms-full.txt` の書式が変わってから、この表では対応を示すチェックマークが出力されていません。そのため、空のセルが非対応を意味するとは限りません。

- [Extension Support Matrix - MCP Docs](https://modelcontextprotocol.io/extensions/client-matrix#platforms-and-gateways)

## 新規追加されたページ

<!-- light:new-pages:start -->
今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。
<!-- light:new-pages:end -->

## 大幅に更新されたページ

<!-- light:updated-pages:start -->
今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更が最も多かった Understanding Authorization in MCP も計 39 行（追加 33 行・削除 6 行）で、軽微な更新に当たります（ハイライト 1〜3 参照）。
<!-- light:updated-pages:end -->

## 軽微な更新

<!-- light:minor-updates:start -->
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
<!-- light:minor-updates:end -->

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-12-02.md](./archives/latest/2026-12-02.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-12-02.md](./archives/latest-detail/2026-12-02.md)

<!--
base_commit: a1dc6b09cf265066de9db2b95192b79f3a9be646
head_commit: 01cca93b9814f8c517ac6b36da9437d1b1e2ee64
generated_at_full: 2026-12-04T15:19:54+09:00
-->
