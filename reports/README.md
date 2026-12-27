# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| レポート更新日時（JST） | 出典の最終確認日時（JST） | 最新の検知日時（JST） |
| --- | --- | --- |
| 2026-12-27 10:31:11 | 2026-12-27T10:30:14+09:00 | 2026-12-27T06:00:02+09:00 |

検証完了 5件 ／ 検証不能 0件。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 2件 | 3件 | 0件 | 0件 |

対象5件（vLLM PR 2件、llama.cpp リリース 1件・PR 1件、Ollama PR 1件）を一次ソースで検証しました。vLLM #78129（FP8 MoE + LoRA起動クラッシュ修正）、llama.cpp b13723（Vulkan GATED_DELTA_NET最適化）、llama.cpp #35983（GLM-5.4/glm-dsaのDFlashドラフトモデル向け層入力記録）は実環境での動作確認が必要なため「要実測」、vLLM #78132（Muse Glimmerマルチモーダル対応）とOllama #20942（CohereParserのツール呼び出し破棄修正）は未マージの修正・機能追加のため「要検討」と判定しました。いずれも第三者による性能再現は未確認です。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Rust Frontend\]\[Multimodal\] Support image and video inputs for Muse Glimmer](https://github.com/vllm-project/vllm/pull/78132) | \[事実\] vLLMのRustフロントエンド（vllm-chat）に、Muse Glimmer（model_type: "muse_glimmer"、1.0および1.5系）の画像・動画入力を扱うMuseGlimmerSpecとMuseGlimmerVisionProcessorを追… | 🔵 要検討 | \[事実\] 投稿者ローカル検証: macOS Apple Silicon、cargo 1.95.0、commit a76c27b868beb17699e9edc48d859b23288ffe11。car… |
| New [\[Bugfix\]\[MoE\]\[LoRA\] Stash unquantized hidden states during Triton MoE warmup](https://github.com/vllm-project/vllm/pull/78129) | \[事実\] FP8 MoEモデルを--enable-lora付きで起動した際、Triton MoEウォームアップ（vllm/model_executor/warmup/triton_moe_warmup.py）がFP8量子化済みhidden_statesをそのまま渡し、_fused… | 🟢 要実測 | \[事実\] 投稿者ローカル検証: CPUユニットテスト（commit 10b5f6aeeabc21d24e16ef847b2adfa890b24a83）。pytest tests/model_execu… |
| New [b13723](https://github.com/ggml-org/llama.cpp/releases/tag/b13723) | \[事実\] llama.cppプレリリースb13723。VulkanバックエンドのGATED_DELTA_NETシェーダーで、トークンごとの2回のsubgroup reductionをvec3の1回に統合する変更（#35618）を含む。NVIDIAコンパイラの性能問題も回避すると記… | 🟢 要実測 | \[事実\] Vulkanバックエンド。リリースノート記載の測定環境はRTX 5090およびRTX 4070（KDA prefill op time、Kimi-Linear-48B-A3B IQ1_M、Q… |
| New [model/parsers: select earliest block opener in CohereParser](https://github.com/ollama/ollama/pull/20942) | \[事実\] OllamaのCohereParser（model/parsers/cohere.go）で、同一チャンク内に&lt;&#124;START_ACTION&#124;&gt;の後に&lt;&#124;START_TEXT&#124;&gt;または&lt;&#124;START_RESPONSE&#124;&gt;が現れると、先行するツール呼び出しブロックが破棄される… | 🔵 要検討 | \[事実\] 投稿者によるユニットテスト実行（go test -v ./model/parsers -run TestCohere）。OS・ハードウェア・Goバージョンの記載なし。 |
| New [glm-dsa : record layer inputs for DFlash draft models](https://github.com/ggml-org/llama.cpp/pull/35983) | \[事実\] GLM-5.4（glm-loop）およびグラフを共有するglm-dsaで、DFlashドラフトモデル向けに層入力を記録する変更（open・未マージ、1 commit、+109/-1、2 files）。修正前は--spec-type draft-dflash2が最初のリク… | 🟢 要実測 | \[事実\] CPUおよびCUDAでtest-llama-archsを実行（CPUで全167テスト通過）。実重みテスト: RTX PRO 6000 Blackwell 1基、commit 29bf7a1b… |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。

**[詳細レポート](judgments/2026-12-27T103002+0900-c2347bc0/README.md)**

- **\[Rust Frontend\]\[Multimodal\] Support image and video inputs for Muse Glimmer：** 未確認 — Buildkite CI（tests/entrypoints/e2e/frontend_parity）の実行結果およびマージ見込みは未確認。／モデル自体のライセンス原文・重み公開状況・ベンチマークはPR対象外（ランタイムPRのため該当なし／未確認）。
- **\[Bugfix\]\[MoE\]\[LoRA\] Stash unquantized hidden states during Triton MoE warmup：** 未確認 — GPU環境（Triton MoE経路）でのE2E起動およびOOM時のバッファ解放挙動は未確認。／CI結果およびコメント3件の詳細は未確認。
- **b13723：** 未確認 — AMD/Intel GPUを含む他ベンダーのVulkan環境での効果・回帰の有無は未確認。／第三者による性能再現は未確認。
- **model/parsers: select earliest block opener in CohereParser：** 未確認 — CIステータスおよび実モデル（Cohere系）でのストリーミング出力検証結果は未確認。／PRの収録リリースは未確認。
- **glm-dsa : record layer inputs for DFlash draft models：** 未確認 — glm-dsa実重みでの動作確認、推論速度（tok/s）の変化、品質評価は未確認。／第三者による再現は未確認。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
