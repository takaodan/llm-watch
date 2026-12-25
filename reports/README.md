# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-25 10:31:14 | 2026-12-25T10:30:23+09:00 | 2026-12-25T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 2件 | 1件 | 1件 | 1件 |

2026-12-25にOllamaのPR 1件とvLLMのPR 3件・リリース1件の計5件を検証しました。vLLMではJuiceFSでの自動チェックポイントプリフェッチ（#77518）、gfx942向けQuark MXFP4 AITERカーネル適用（#77524、Draft）、対応アクセラレータでのRL補助出力コピーのpinned memory化（#77535）がいずれも未マージのオープンPRであり、性能・精度面の報告から要検討または要実測と判定しました。vLLM v0.36.0rc2はリリースページの存在は確認できたものの本文が取得できず保留、Ollama #20879はデスクトップUIの更新確認不具合修正のため対象外としました。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [app/ui: check for model updates against the server's models](https://github.com/ollama/ollama/pull/20879) | OllamaデスクトップUIのモデル更新確認（modelUpstream）を、アプリ自身のローカルmodelsフォルダではなくサーバーの一覧APIからダイジェストと日付を取得して判定するよう変更するオープンPR（#20554関連、未マージ）。 | 🔴 対象外 | 投稿者環境: Windows (386 build), go test ./app/ui/ ./app/server/ ./app/store/ ./manifest/ (fake registry … |
| New [\[Feature\]\[Model Loader\] Enable automatic checkpoint prefetch on JuiceFS](https://github.com/vllm-project/vllm/pull/77518) | vLLMのsafetensors_weights_iteratorでfuse.juicefsを認識済みネットワークファイルシステムに追加し、チェックポイント総サイズが利用可能RAMの90%以内に収まる場合にバックグラウンド自動プリフェッチを有効化するオープンPR（未マージ）。 | 🔵 要検討 | 投稿者測定: Kubernetes, NVIDIA L20 48 GB, 128 GiB host RAM, JuiceFS CSI v0.34.0 / juicedata/mount:ce-v1.4… |
| New [\[ROCm\]\[Quantization\] Run Quark MXFP4 experts on AITER's W4A16 kernel on gfx942](https://github.com/vllm-project/vllm/pull/77524) | ROCm gfx942 (MI300X/MI325X) でVLLM_ROCM_USE_AITER=1時、512 expertsかつAITERにチューニング済み設定があるQuark MXFP4 SiLU expertsにAITER_TRITON_MXFP4_BF16カーネルを適用し… | 🟢 要実測 | 投稿者測定: MI300X 1 GPU, vllm/vllm-openai-rocm:nightly (vLLM g124544149, torch 2.14.0+rocm10.1.0), Qwen3… |
| New [\[Bugfix\]\[RL\] Use pinned memory for auxiliary output copies on supported accelerators](https://github.com/vllm-project/vllm/pull/77535) | RL向け補助出力（routed expert IDs等）のコピーにおいて、src.is_cudaのみに限定されていたpinned memory割り当てとnon_blocking転送を、pinned memoryをサポートする他アクセラレータへ拡張し、CPU/アクセラレータ混在時の… | 🔵 要検討 | 投稿者測定: Qwen4-35B-A3B BF16, TP=4, vLLM 99330f37 + vLLM-Ascend 60eefc2a, Python 3.12.13, 40 GSM8K prom… |
| New [v0.36.0rc2](https://github.com/vllm-project/vllm/releases/tag/v0.36.0rc2) | vllm-project/vllm のリリース候補タグ v0.36.0rc2。 | 🟡 保留 | 未確認（リリースノート本文未取得） |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-25T103002+0900-fc1505a6/README.md)**

- **app/ui: check for model updates against the server's models：** 未確認 — 実サーバー環境でのデスクトップアプリ動作確認／レビュー・マージ・収録リリースの有無
- **\[Feature\]\[Model Loader\] Enable automatic checkpoint prefetch on JuiceFS：** 未確認 — 第三者による再現の有無／マージ・収録リリースの有無／本PRコミットc878350自体での実環境ベンチマーク
- **\[ROCm\]\[Quantization\] Run Quark MXFP4 experts on AITER's W4A16 kernel on gfx942：** 未確認 — ROCm/aiter#10157のマージ状況／Qwen3.5-397B実モデル・通信あり環境でのエンドツーエンド性能と精度／第三者による再現の有無
- **\[Bugfix\]\[RL\] Use pinned memory for auxiliary output copies on supported accelerators：** 未確認 — 現在のmainでの実機性能（診断測定は固定リビジョン99330f37で実施）／第三者による再現の有無／マージ・収録リリースの有無
- **v0.36.0rc2：** 未確認 — v0.36.0rc2の変更内容・収録PR一覧・破壊的変更の有無／プレリリース扱い・ドラフト解除状態の詳細

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
