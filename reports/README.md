# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| レポート更新日時（JST） | 出典の最終確認日時（JST） | 最新の検知日時（JST） |
| --- | --- | --- |
| 2026-12-28 10:31:07 | 2026-12-28T10:30:24+09:00 | 2026-12-28T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 1件 | 1件 | 3件 | 0件 |

llama.cppのプレリリース2件（BF16アクティベーションのオプトイン対応と、NVIDIA GPU向けCUDA mul_matカーネル追加）を確認しました。ollamaのPR3件はいずれもオープン・未マージのため保留とします。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [b13733](https://github.com/ggml-org/llama.cpp/releases/tag/b13733) | \[事実\] ggml-org/llama.cpp のプレリリース b13733で、PR #33975「llama : opt-in BF16 activations (`--act-type bf16`)」が収録されました（ 取得日: 2026-12-28T10:30:24+09:… | 🟢 要実測 | PR #33975 の評価環境: DGX Spark, `-fa on -ub 2048`, ABBA order, `--act-type f32` → `bf16`（ 取得日: 2026-12-2… |
| New [cmd: preserve model system prompt when saving from a parent model](https://github.com/ollama/ollama/pull/20973) | \[事実\] ollama/ollama の PR #20973「cmd: preserve model system prompt when saving from a parent model」（作成日時: 2026-12-27T14:56:53Z, state: open, m… | 🟡 保留 | 該当なし（未マージPR。本文に特定ハードウェア・バックエンドの評価条件の記載なし）。 |
| New [server: preserve numeric tool arguments from local model parsers](https://github.com/ollama/ollama/pull/20970) | \[事実\] ollama/ollama の PR #20970「server: preserve numeric tool arguments from local model parsers」（作成日時: 2026-12-27T14:41:07Z, state: open, me… | 🟡 保留 | 投稿者が PR 本文に記載したテストコマンド: `go test -count=1 ./server ./api ./model/parsers ./middleware ./openai ./ant… |
| New [b13732](https://github.com/ggml-org/llama.cpp/releases/tag/b13732) | \[事実\] ggml-org/llama.cpp のプレリリース b13732で、PR #36014「CUDA: add mul_mat kernels for skinny matrices at few columns」が収録されました（ 取得日: 2026-12-28T10:… | 🔵 要検討 | PR #36014 の評価環境: RTX PRO 6000 Blackwell (CUDA 13.4), `llama-batched-bench -m &lt;model&gt; -ngl 99 -fa on … |
| New [model/parsers: match multiline FunctionGemma tool arguments](https://github.com/ollama/ollama/pull/20969) | \[事実\] ollama/ollama の PR #20969「model/parsers: match multiline FunctionGemma tool arguments」（作成日時: 2026-12-27T14:38:22Z, state: open, merged_… | 🟡 保留 | 該当なし（未マージPR。本文に特定ハードウェア・バックエンドの評価条件の記載なし）。 |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。

**[詳細レポート](judgments/2026-12-28T103002+0900-5a020a88/README.md)**

- **b13733：** 未確認 — 第三者による再現の有無は未確認。／PR #33975 本文のベンチマーク表のうち tg128 以降の行は取得範囲（先頭2000文字）を超えたため未確認。／モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムリリースのため該当なし。
- **cmd: preserve model system prompt when saving from a parent model：** 未確認 — マージ可否・収録予定リリースは未確認。／第三者による再現の有無は未確認。／モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムPRのため該当なし。
- **server: preserve numeric tool arguments from local model parsers：** 未確認 — マージ可否・収録予定リリースは未確認。／第三者による再現の有無は未確認。／モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムPRのため該当なし。
- **b13732：** 未確認 — 第三者による再現の有無は未確認。／PR #36014 本文の BF16 行列を含まないモデル2件の比較表は取得範囲（先頭2000文字）を超えたため未確認。／モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムリリースのため該当なし。
- **model/parsers: match multiline FunctionGemma tool arguments：** 未確認 — マージ可否・収録予定リリースは未確認。／第三者による再現の有無は未確認。／モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムPRのため該当なし。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
| 2026-12-28 10:30 JST | 5件 | [検証レポート](judgments/2026-12-28T103002+0900-5a020a88/README.md) |
| 2026-12-27 10:30 JST | 5件 | [検証レポート](judgments/2026-12-27T103002+0900-c2347bc0/README.md) |
| 2026-12-26 17:33 JST | 5件 | [検証レポート](judgments/2026-12-26T173314+0900-4d6e3c14/README.md) |
| 2026-12-26 10:30 JST | 5件 | [検証レポート](judgments/2026-12-26T103002+0900-6bd65fe2/README.md) |
| 2026-12-25 10:30 JST | 5件 | [検証レポート](judgments/2026-12-25T103002+0900-fc1505a6/README.md) |
| 2026-12-24 10:30 JST | 5件 | [検証レポート](judgments/2026-12-24T103002+0900-762afa5b/README.md) |
| 2026-12-23 10:30 JST | 5件 | [検証レポート](judgments/2026-12-23T103002+0900-ca453eab/README.md) |
| 2026-12-21 14:54 JST | 5件 | [検証レポート](judgments/2026-12-21T145444+0900-c3d3700e/README.md) |
| 2026-12-21 13:30 JST | 5件 | [検証レポート](judgments/2026-12-21T133039+0900-5ef4ff2a/README.md) |
| 2026-12-21 13:11 JST | 5件 | [検証レポート](judgments/2026-12-21T131133+0900-304f7f34/README.md) |
| 2026-12-21 11:42 JST | 5件 | [検証レポート](judgments/2026-12-21T114251+0900-dc38ad94/README.md) |
| 2026-12-21 10:30 JST | 5件 | [検証レポート](judgments/2026-12-21T103001+0900-0a13532e/README.md) |
| 2026-12-17 16:59 JST | 5件 | [検証レポート](judgments/2026-12-17T165949+0900-a8793cc7/README.md) |
| 2026-12-16 18:17 JST | 3件 | [検証レポート](judgments/2026-12-16T181730+0900-bbdd5775/README.md) |
| 2026-12-06 12:31 JST | 20件 | [検証レポート](judgments/2026-12-06T123143+0900-103c631d/README.md) |
| 2026-12-06 12:22 JST | 20件 | [検証レポート](judgments/2026-12-06T122252+0900-e0a066f4/README.md) |
| 2026-12-03 15:29 JST | 17件 | [検証レポート](judgments/2026-12-03T152925+0900-64434d1a/README.md) |
| 2026-12-03 15:26 JST | 2件 | [検証レポート](judgments/2026-12-03T152634+0900-1f24ad62/README.md) |
| 2026-12-03 | llama.cppのリリース2件 | [要検討2件](judgments/2026-12-03-manual-01/README.md) |
