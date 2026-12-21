# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-21 13:31:17 | 2026-12-21T13:31:00+09:00 | 2026-12-21T12:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 3件 | 2件 | 0件 | 0件 |

vLLM PR #76062、llama.cpp PR #35344、およびllama.cppリリース b13549〜b13551 の計5件を一次ソースに基づき検証した。PR 2件はいずれもopen状態であり、Mistral 5のEPLB+MTP対応 (#76062) は要検討、Nemotron-H系の状態キャッシュ量子化 (#35344) とCUDA MMQでのIQ2_S再量子化 (b13551) は実測による性能・メモリ影響の確認が推奨されるため要実測と判定した。b13549およびb13550は互換性・カーネル整理の観点で要検討とした。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [\[Model\] Enable EPLB for Mistral 5 with MTP](https://github.com/vllm-project/vllm/pull/76062) | Mistral 5 (Mistral5ForCausalLM) で --enable-eplb と MTP (Multi-Token Prediction) 投機的デコーディングの併用を有効化する修正 (open PR #76062)。 | 🔵 要検討 | GPU: single NVIDIA GB300 (SM103)、バックエンド: MARLIN (target MoE) / FlashInfer CuTe-DSL (MTP draft)、モデル: … |
| 🆕 NEW [llama : support recurrent state cache quantization (-cts) for Nemotron-H / Nemotron-H-MoE](https://github.com/ggml-org/llama.cpp/pull/35344) | Nemotron-H / Nemotron-H-MoE (Mamba-2ハイブリッド) 向けに再帰状態キャッシュ量子化 (-cts f16 / q8_0) をサポートする修正 (open PR #35344)。 | 🟢 要実測 | GPU: RTX 5090 32GB (sm_120, CUDA 12.8)、設定: -ngl 99、モデル: Nemotron-Labs-Cascade-3-30B-A3B Q4_K_M / Mus… |
| 🆕 NEW [b13549](https://github.com/ggml-org/llama.cpp/releases/tag/b13549) | llama.cpp リリース b13549: GPT-NeoXのデフォルト活性化関数をGELU_ERFに変更し、hidden activationメタデータの保存・読み込みに対応 (#33441)。 | 🔵 要検討 | llama.cpp リリース b13549 (CPU/GPU各プラットフォーム向けバイナリ提供) |
| 🆕 NEW [b13550](https://github.com/ggml-org/llama.cpp/releases/tag/b13550) | llama.cpp リリース b13550: ggml-cuda の MMVQ カーネル起動の簡素化 (#35142)。 | 🔵 要検討 | llama.cpp リリース b13550 (CUDAバックエンド) |
| 🆕 NEW [b13551](https://github.com/ggml-org/llama.cpp/releases/tag/b13551) | llama.cpp リリース b13551: CUDA MMQ MMAパス向けにロード時に IQ2_S を Q8_0 へ再量子化する機能を追加 (#35307)。 | 🟢 要実測 | llama.cpp リリース b13551 (CUDAバックエンド、MMQ MMAパス) |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-21T133039+0900-5ef4ff2a/README.md)**

- **\[Model\] Enable EPLB for Mistral 5 with MTP：** 未確認 — 第三者による独立再現の有無は未確認。／マルチランク分散環境 (TP &gt; 1 / DP &gt; 1) での実測性能は未確認。
- **llama : support recurrent state cache quantization (-cts) for Nemotron-H / Nemotron-H-MoE：** 未確認 — 第三者による独立再現の有無は未確認。／CPUバックエンドでの -cts 実行時の性能変化は未確認。
- **b13549：** 未確認 — 推論性能や精度への具体的な数値影響はリリースノートに記載がなく未確認。
- **b13550：** 未確認 — カーネル起動簡素化による具体的な速度変化はリリースノートに記載がなく未確認。
- **b13551：** 未確認 — IQ2_S の Q8_0 再量子化による具体的な速度向上幅やVRAM増加量はリリースノートに記載がなく未確認。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
