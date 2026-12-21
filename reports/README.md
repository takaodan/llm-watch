# 検証レポート

[プログラムの説明](../README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-21 10:30:53 | 2026-12-21T10:30:28+09:00 | 2026-12-21T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 5件 | 0件 | 0件 | 0件 |

vLLMの未マージPR 5件を一次ソースで確認し、いずれも性能・機能・不具合修正の観点から要検討と判定しました。独立再現はいずれも未確認です。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [\[Perf\]\[Model\] Limit workspace for BF16 FlashInfer CUTLASS experts](https://github.com/vllm-project/vllm/pull/75967) | FlashInfer CUTLASS BF16 expertsのワークスペースをcutlass_moe_chunk_sizeでチャンク分割制限可能にし、CPU重みオフロード時の残差融合維持、GDPプリフィル分割計画再利用、SDSA等長クエリ計算の簡略化を行うvLLM PR（ope… | 🔵 要検討 | 対象: vLLM（NVIDIA GPU / FlashInfer CUTLASS BF16 experts、CPU重みオフロード）。モデル固有項目は該当なし。評価環境・CUDA/精度/サービング条件は… |
| 🆕 NEW [\[MM\] Support mm_device_do_normalize for HyperCLOVA X V2](https://github.com/vllm-project/vllm/pull/75973) | HyperCLOVA X V2（HCXVisionV2ForCausalLM）でデバイス側入力正規化（mm_device_do_normalize）をサポートするvLLM PR（open、未マージ）。 | 🔵 要検討 | 対象: vLLMマルチモーダル（HCXVisionV2ForCausalLM、120GB以上のGPUメモリ環境）。モデル固有項目は該当なし。 |
| 🆕 NEW [\[KV Offload\] Support KVCR NIXL SSD Pooling G3 configuration](https://github.com/vllm-project/vllm/pull/75983) | KVCR二次ティアにNIXL SSD Pooling（ssd_pooling_g3）をG3バックエンドとして追加し、ローカルDPランクごとのストレージターゲット選択をサポートするvLLM PR（open、未マージ）。 | 🔵 要検討 | 対象: vLLM KV Offload（KVCR、NIXL SSD Pooling、Python 3.12.3、vLLM 3553aaeae0eb7f8f1ba2a02f1c9cd99156baee6… |
| 🆕 NEW [\[Bugfix\]\[Model Loader\] Seed dummy weights by parameter name and global expert ID](https://github.com/vllm-project/vllm/pull/75993) | DummyModelLoaderでダミー重みのシードをパラメータのフルパス名とグローバルエキスパートIDから生成するように修正するvLLM PR（open、未マージ、Fixes #75939）。 | 🔵 要検討 | 対象: vLLM Model Loader（DummyModelLoader、MoE / Expert Parallel構成）。モデル固有項目は該当なし。テスト・ベンチマーク環境は未確認。 |
| 🆕 NEW [\[Attention\] Support nvfp4_4over6 KV cache on FlashInfer FA2 path](https://github.com/vllm-project/vllm/pull/75999) | FlashInfer FA2パス（SM80、SM90、SM120）でnvfp4_4over6 KVキャッシュをサポートするvLLM PR（open、未マージ）。 | 🔵 要検討 | 対象: vLLM Attention（FlashInfer FA2パス、SM80/SM90/SM120、FlashInfer 0.7.7、A100 80GBで動作確認）。モデル固有項目は該当なし。 |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-21T103001+0900-0a13532e/README.md)**

- **\[Perf\]\[Model\] Limit workspace for BF16 FlashInfer CUTLASS experts：** 未確認 — CUDA実行結果・精度評価・サービングベンチマーク値／収録リリースバージョン／第三者による独立再現の有無
- **\[MM\] Support mm_device_do_normalize for HyperCLOVA X V2：** 未確認 — 収録リリースバージョン／第三者による独立再現の有無
- **\[KV Offload\] Support KVCR NIXL SSD Pooling G3 configuration：** 未確認 — サービングベンチマークのコマンド・条件・生出力／収録リリースバージョン／第三者による独立再現の有無
- **\[Bugfix\]\[Model Loader\] Seed dummy weights by parameter name and global expert ID：** 未確認 — テスト実行結果と評価環境／収録リリースバージョン／第三者による独立再現の有無
- **\[Attention\] Support nvfp4_4over6 KV cache on FlashInfer FA2 path：** 未確認 — 実モデルでの精度・スループット評価結果／収録リリースバージョン／第三者による独立再現の有無

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
| 2026-12-21 10:30 JST | 5件 | [検証レポート](judgments/2026-12-21T103001+0900-0a13532e/README.md) |
| 2026-12-17 16:59 JST | 5件 | [検証レポート](judgments/2026-12-17T165949+0900-a8793cc7/README.md) |
| 2026-12-16 18:17 JST | 3件 | [検証レポート](judgments/2026-12-16T181730+0900-bbdd5775/README.md) |
| 2026-12-06 12:31 JST | 20件 | [検証レポート](judgments/2026-12-06T123143+0900-103c631d/README.md) |
| 2026-12-06 12:22 JST | 20件 | [検証レポート](judgments/2026-12-06T122252+0900-e0a066f4/README.md) |
| 2026-12-03 15:29 JST | 17件 | [検証レポート](judgments/2026-12-03T152925+0900-64434d1a/README.md) |
| 2026-12-03 15:26 JST | 2件 | [検証レポート](judgments/2026-12-03T152634+0900-1f24ad62/README.md) |
| 2026-12-03 | llama.cppのリリース2件 | [要検討2件](judgments/2026-12-03-manual-01/README.md) |
