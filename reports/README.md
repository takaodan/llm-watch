# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-23 10:31:19 | 2026-12-23T10:30:58+09:00 | 2026-12-23T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 3件 | 1件 | 0件 | 1件 |

GitHub PR 5件を検証しました。ollamaのGemma 4ツール呼び出しパース修正（#20794）、ollamaのDeepSeek V4.1大きな整数引数丸め修正（#20801）、vLLMのRun:ai streamer不完全チェックポイント拒否修正（#76875）の3件は未マージの不具合修正として「要検討」、llama.cppのCUDA向けQ4_F DP4A・Tensor Core対応（#35531）はDraft・V100マイクロベンチマークのみのため「要実測」、vLLMのCIテスト閾値変更（#76874）は製品動作への直接変更がないため「対象外」と判定しました。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [model/parsers: repair Gemma 4 tool calls with a trailing extra string delimiter](https://github.com/ollama/ollama/pull/20794) | Gemma 4のツール呼び出しパース時に、末尾の閉じ括弧直前に余分な`&lt;&#124;"&#124;&gt;`文字列区切りが出力された場合、単一の余分な`&lt;&#124;"&#124;&gt;`を削除してJSON変換・アンマーシャルを試みる狭い修復候補`repairGemma4TrailingExtraStringDelimiter`… | 🔵 要検討 | 対象ランタイム: ollama/ollama（Go）。パーサー単体テスト（go test / go vet / go build）。GPU/実モデル推論環境はPR本文に記載なし。 |
| New [model/parsers: preserve large integer tool arguments in DeepSeek V4.1](https://github.com/ollama/ollama/pull/20801) | DeepSeek V4.1のツール呼び出しで`lookup(id=9007199254740993)`等の大きな整数引数が`float64`経由で丸められる問題（#20452）に対し、Inkling 2の変換ヘルパーをDeepSeekと共有して大きな整数リテラルを正確に保持するP… | 🔵 要検討 | 対象ランタイム: ollama/ollama（Go）。固定DSML出力とPythonの整数デコーダ、および`go test -count=1 -race ./model/parsers ./api`に… |
| New [\[CI\] Adjust the Mooncake seeding time limit and disable model share test autotuning](https://github.com/vllm-project/vllm/pull/76874) | CIテスト`test_d2d_weight_seeding_cross_host`（Mooncake TCP、B200）のタイムアウト上限を10秒から30秒に引き上げ、`test_engine_model_share_e2e`でFlashInfer autotuningの無効化を… | 🔴 対象外 | CI環境: vLLM mainブランチ B200ジョブ（Mooncake TCP）、および検証環境 Python 3.12.3 / Linux aarch64 / GB200 / Mooncake 0… |
| New [\[Bugfix\]\[Model Loader\] Reject incomplete checkpoints in the Run:ai streamer](https://github.com/vllm-project/vllm/pull/76875) | vLLMのRun:ai model streamerローダーで、重みやインデックス記載シャードが欠損した不完全なチェックポイントを拒否する修正PR（#75730）。4ファイル追加66行・削除3行。2026-12-23T10:30:58+09:00時点でopen（未マージ）。 | 🔵 要検討 | 対象ランタイム: vLLM（Run:ai streamerローダー）。投稿者の検証環境: RTX 3090、Python 3.14、モデル`Qwen/Qwen3-0.6B`（一部欠損）。CIではAMD… |
| New [ggml-cuda: add Q4_F DP4A and Tensor Core support](https://github.com/ggml-org/llama.cpp/pull/35531) | ggml-cudaに新量子化形式`Q4_F`のDP4A MMVQ/MMQおよび融合アンパック付きVolta W4A16 Tensor Coreカーネルを追加するDraft PR。PR #35521依存。57ファイル追加2669行・削除28行。2026-12-23T10:30:58… | 🟢 要実測 | 対象ランタイム・バックエンド: ggml-org/llama.cpp（CUDA / SM61・SM70）。投稿者のベンチマーク環境: V100 SXM2 @1Ghz（N=4096, K=4096、マイ… |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-23T103002+0900-ca453eab/README.md)**

- **model/parsers: repair Gemma 4 tool calls with a trailing extra string delimiter：** 未確認 — 収録リリース・マージ時期（未マージ）。／実モデル（Gemma 4）を用いたエンドツーエンドのツール呼び出し検証結果。／第三者による独立再現。／モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。
- **model/parsers: preserve large integer tool arguments in DeepSeek V4.1：** 未確認 — 収録リリース・マージ時期（未マージ）。／実モデル推論での動作確認。／第三者による独立再現。／モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。
- **\[CI\] Adjust the Mooncake seeding time limit and disable model share test autotuning：** 未確認 — 収録リリース番号（未確認）。／PR本文で保留とされた2回目のGB200 GPU検証結果。／モデル重み・ライセンス等のモデル固有項目はCI PRのため該当なし。
- **\[Bugfix\]\[Model Loader\] Reject incomplete checkpoints in the Run:ai streamer：** 未確認 — 収録リリース・マージ時期（未マージ）。／オブジェクトストレージ利用時および`secondary_weights`利用モデル（Ultravox、Kimi-Audio等）での実動確認。／第三者による独立再現。／モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。
- **ggml-cuda: add Q4_F DP4A and Tensor Core support：** 未確認 — 依存PR #35521のマージ状況および本PRの収録リリース（未マージ）。／フルモデルでの推論速度・品質（perplexity等）ベンチマーク。／Volta（SM70）・SM61以外の新しいGPUアーキテクチャでの動作と性能。／第三者による独立再現。／モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当な…

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
