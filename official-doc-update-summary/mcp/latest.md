---
対象期間: 2026年11月28日 〜 2026年12月01日
作成日: 2026-12-01
---

# MCP 公式ドキュメント更新サマリ

```markdown
今回の対象期間の取り込みは 3 回で、差分が出たのは最後の 1 回（2026年12月02日の実行分）の本文 `llms-full.txt` だけでした。変更は Extension Support Matrix の 1 ページで計 11 行（追加 7 行・削除 4 行）にとどまり、索引 `llms.txt` は変わっていません。中心は、拡張の対応表の Events の列で、対応するクライアントが増え、Partial の表記にどの配信モードに対応しているかが付くようになったことです。

主要なものを以下に挙げます。

1. Extension Support Matrix の対応表に、クライアント Eve・Hermes Agent・OpenClaw の 3 行が加わり、いずれも Events が Partial (webhook) とされた（クライアントは 18 から 21 に）
2. 同じ表で、fast-agent の Events の空だったセルに Partial (poll, push) が入った
3. Events の列の Partial の表記に配信モードが付き（ChatGPT は Partial (webhook)、OpenCode は Partial (push)）、表の後の注記もそれに合わせて書き換えられた
```

## ハイライト

1. [**拡張の対応表に Eve・Hermes Agent・OpenClaw の 3 クライアントが加わった**](./latest-detail.md#1-拡張の対応表に-evehermes-agentopenclaw-の-3-クライアントが加わった):  
  Extension Support Matrix の Support matrix の表で、OpenCode の行の後に Eve・Hermes Agent・OpenClaw の 3 行が加わった。3 行とも Events の列が `Partial (webhook)` で、クライアントの行は 18 から 21 になった。
2. [**fast-agent の Events の対応が表に載った**](./latest-detail.md#2-fast-agent-の-events-の対応が表に載った):  
  同じ表の fast-agent の行で、空だった Events のセルに `Partial (poll, push)` が入り、fast-agent のリポジトリの `docs/docs/mcp/events.md` へのリンクが付いた。Skills の列の `Partial` は変わっていない。
3. [**Events の Partial の表記に配信モードが付き注記も書き換えられた**](./latest-detail.md#3-events-の-partial-の表記に配信モードが付き注記も書き換えられた):  
  Events の列の `Partial` が、ChatGPT は `Partial (webhook)`、OpenCode は `Partial (push)` になった。表の後の注記も、ChatGPT と OpenCode を名指しして配信モードを説明する書き方から、「Partial は poll・push・webhook のうちクライアントが対応する配信モードを示す」という書き方に変わった。

## 新規追加されたページ

今回の対象期間に新たに追加されたページはありません。本文 `llms-full.txt` の収録ページ数（165 件。URL としては 164 件）と、索引 `llms.txt`（エントリ 366 件）は前回と同じです。

## 大幅に更新されたページ

今回の対象期間に大幅な更新（本文 50 行以上の変更）があったページはありません。変更は Extension Support Matrix の 1 ページで計 11 行（追加 7 行・削除 4 行）にとどまり、軽微な更新に当たります（ハイライト 1 参照）。

## 軽微な更新

今回差分が出たファイルは `llms-full.txt` の 1 件で、既存の 1 ページ（Extension Support Matrix）に次の変更がありました。

**機能改善**

- Extension Support Matrix の Support matrix の表に、クライアント Eve・Hermes Agent・OpenClaw の行を追加し（いずれも Events が `Partial (webhook)`）、クライアントは 21 になった（詳細はハイライト 1 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- 同じ表の fast-agent の行で、Events のセルに `Partial (poll, push)` を追加（詳細はハイライト 2 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- 同じ表の Events の列で、ChatGPT を `Partial (webhook)`、OpenCode を `Partial (push)` とし、Partial に配信モードを添える表記に変更（詳細はハイライト 3 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)
- 表の後の注記を、Partial は poll・push・webhook のうちクライアントが対応する配信モードを示す、という説明に書き換え（詳細はハイライト 3 参照） — [Extension Support Matrix](https://modelcontextprotocol.io/extensions/client-matrix#support-matrix)

## 関連リンク

- 前回サマリ(ライト版): [./archives/latest/2026-11-28.md](./archives/latest/2026-11-28.md)
- 前回サマリ(詳細版): [./archives/latest-detail/2026-11-28.md](./archives/latest-detail/2026-11-28.md)

<!--
base_commit: ef46fc878d90bcf80f2466fa6ac81d358e6c2d2d
head_commit: 702e489cc649cb000ce9355e9f5015c983722355
generated_at_full: 2026-12-02T15:23:46+09:00
-->
