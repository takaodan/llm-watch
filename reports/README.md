# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| レポート更新日時（JST） | 出典の最終確認日時（JST） | 最新の検知日時（JST） |
| --- | --- | --- |
| 2026-12-30 10:31:11 | 2026-12-30T10:30:11+09:00 | 2026-12-30T06:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 2件 | 2件 | 1件 | 0件 |

2026年12月29日に作成されたvLLMとllama.cppの未マージPR 5件を一次ソースで確認した。Vulkanの非連続ARGMAX対応とBERTリランカーのtoken type修正の2件は要実測、LFM2-2.6Bのbatch invariance検証ドキュメント追加とMetal演算対応表の再生成の2件は要検討、未サポートのzero_expert_typeに対するエラー明確化は保留と判定した。いずれも第三者による再現は未確認である。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Docs\] Add LFM2-2.6B to batch invariance tested models](https://github.com/vllm-project/vllm/pull/78847) | \[事実\] docs/features/batch_invariance.md に1行を追加し、密モデル LiquidAI/LFM2-2.6B（22 ShortConv層 + 8 full-attention層）を batch invariance 検証済みモデル一覧の LFM2 … | 🔵 要検討 | \[事実\] NVIDIA GeForce RTX 5090 (SM 12.0, BF16, TP=1)、WSL2、Ubuntu 24.04、driver 621.47、Python 3.14.11、Py… |
| New [\[Bugfix\] Clear error for unsupported zero_expert_type](https://github.com/vllm-project/vllm/pull/78844) | \[事実\] vllm/model_executor/layers/fused_moe/fused_moe.py の zero_experts_compute_triton で、identity 以外の zero_expert_type に対し UnboundLocalError で… | 🟡 保留 | \[事実\] RTX 2070、Python 3.13.12、vLLM 0.36.0 ビルド（コミット 6f6db86）に変更ファイルを上書きして単体テスト実行。エンドツーエンドのサービング実行はなし。 |
| New [docs : regenerate Metal op support table](https://github.com/ggml-org/llama.cpp/pull/36240) | \[事実\] Apple M4 Pro 上で test-backend-ops support --output csv -b MTL0 と scripts/create_ops_docs.py を実行し、docs/ops/Metal.csv と docs/ops.md を再生成する… | 🔵 要検討 | \[事実\] Apple M4 Pro、コミット 333ab2e26dcde7a169f85dade54aa1de3845265d、Release ビルド、-DGGML_METAL=ON。 |
| New [vulkan : support non-contiguous ARGMAX](https://github.com/ggml-org/llama.cpp/pull/36239) | \[事実\] ggml/src/ggml-vulkan/vulkan-shaders/argmax.comp と ggml/src/ggml-vulkan/ggml-vulkan.cpp を変更し、Vulkan バックエンドで非連続・非アライメントの ARGMAX テンソルに対応する… | 🟢 要実測 | \[事実\] Vulkan0: Intel(R) Graphics (RPL-P), Mesa。 |
| New [model : fix token types for BERT rerankers](https://github.com/ggml-org/llama.cpp/pull/36238) | \[事実\] src/models/bert.cpp を変更し、--pooling rank かつ WPM 語彙の BERT リランカーで各シーケンスの最初の \[SEP\] 以降のトークンに token type 1 を設定する未マージPR。batch や API の変更はない。Fix… | 🟢 要実測 | \[事実\] CPU、F32 重み（ms-marco-MiniLM-L6-v2、ms-marco-TinyBERT-L2-v2、all-MiniLM-L6-v2）、F16 重み（jina-reranker… |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。

**[詳細レポート](judgments/2026-12-30T103002+0900-c0a3c229/README.md)**

- **\[Docs\] Add LFM2-2.6B to batch invariance tested models：** 未確認 — マージ可否および収録予定の vLLM リリースバージョンは未確認。／第三者による再現の有無は未確認。／モデルの重み・ライセンス原文の個別確認は今回未実施（本候補はランタイムのドキュメント更新PR）。
- **\[Bugfix\] Clear error for unsupported zero_expert_type：** 未確認 — マージ可否、#49087 との競合解消方針、収録予定リリースは未確認。／第三者による再現の有無は未確認。
- **docs : regenerate Metal op support table：** 未確認 — マージ可否および収録予定の llama.cpp リリースは未確認。／Apple M4 Pro 以外の Apple Silicon 環境での Metal 演算サポート一致状況は未確認。／第三者による再現の有無は未確認。
- **vulkan : support non-contiguous ARGMAX：** 未確認 — マージ可否および収録予定の llama.cpp リリースは未確認。／AMD/NVIDIA 等の別 Vulkan GPU・ドライバでの正当性と性能は未確認。／第三者による再現の有無は未確認。
- **model : fix token types for BERT rerankers：** 未確認 — マージ可否および収録予定の llama.cpp リリースは未確認。／llama-server の /v1/rerank エンドポイント経由および量子化重み（Q4_K_M 等）での動作・精度は未確認。／第三者による再現の有無は未確認。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
| 2026-12-30 10:30 JST | 5件 | [検証レポート](judgments/2026-12-30T103002+0900-c0a3c229/README.md) |
| 2026-12-29 10:30 JST | 5件 | [検証レポート](judgments/2026-12-29T103002+0900-fb1175a5/README.md) |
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
