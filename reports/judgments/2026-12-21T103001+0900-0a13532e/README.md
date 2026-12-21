# 検証レポート

**更新：2026-12-21 10:30:53 JST**

[最新の検証](../../README.md)

## 🆕 NEW · \[Perf\]\[Model\] Limit workspace for BF16 FlashInfer CUTLASS experts

**🔵 要検討** · 検証完了

### A. 更新内容と判定

FlashInfer CUTLASS BF16 expertsのワークスペースをcutlass_moe_chunk_sizeでチャンク分割制限可能にし、CPU重みオフロード時の残差融合維持、GDPプリフィル分割計画再利用、SDSA等長クエリ計算の簡略化を行うvLLM PR（open、未マージ）。

**判定理由：** \[事実\] PR #75967はopenかつ未マージであり、Ruffとtyはパスしたものの結合変更に対するCUDA・精度・サービング結果はpendingと記載されている（[出典](https://github.com/vllm-project/vllm/pull/75967)）。\[推論\] KVキャッシュ向けGPUメモリ確保やオフロード時の融合維持により性能・メモリ効率の改善が見込まれるため、マージおよびCUDA/精度結果の公開を待って追加検討する価値がある。

**評価環境：** 対象: vLLM（NVIDIA GPU / FlashInfer CUTLASS BF16 experts、CPU重みオフロード）。モデル固有項目は該当なし。評価環境・CUDA/精度/サービング条件は未確認。

### B. 性能報告と再現状況

- \[投稿者の主張\] Ruffおよびtyはパスし、CUDA・精度・サービング結果はpending（[出典](https://github.com/vllm-project/vllm/pull/75967)）。
- \[独立再現\] 未確認（独立ソースによる再現報告なし）。

### C. 負の情報

- 未マージ（open）であり、結合変更に対するCUDA・精度・サービング結果が未完了（pending）。

### D. 未確認事項

- CUDA実行結果・精度評価・サービングベンチマーク値
- 収録リリースバージョン
- 第三者による独立再現の有無

### E. 次の確認

PR #75967のCUDA・精度・サービング結果の追記およびマージ可否・収録リリースを確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/75967](https://github.com/vllm-project/vllm/pull/75967) · 確認 2026-12-21T10:30:28+09:00 — PR状態はopen（未マージ）。MoEワークスペース制限、重みオフロード時の残差融合維持、GDP/SDSA簡略化の変更内容と、Ruff/ty通過・CUDA/精度/サービング結果pendingの記載を確認。

## 🆕 NEW · \[MM\] Support mm_device_do_normalize for HyperCLOVA X V2

**🔵 要検討** · 検証完了

### A. 更新内容と判定

HyperCLOVA X V2（HCXVisionV2ForCausalLM）でデバイス側入力正規化（mm_device_do_normalize）をサポートするvLLM PR（open、未マージ）。

**判定理由：** \[事実\] PR #75973はopenかつ未マージであり、120GB以上のGPUメモリ環境でのvqa_ppl_test（LLaVA-Bench 60画像）でmm_device_do_normalizeがTrue/FalseともにvLLM PPL 13.032313、HF PPL 13.042192（相対差 -0.0757%）で一致したと報告されている（[出典](https://github.com/vllm-project/vllm/pull/75973)）。\[推論\] マルチモーダル前処理のデバイス側オフロード対応として有効性が示されており、マージ状況を確認する価値がある。

**評価環境：** 対象: vLLMマルチモーダル（HCXVisionV2ForCausalLM、120GB以上のGPUメモリ環境）。モデル固有項目は該当なし。

### B. 性能報告と再現状況

- \[投稿者の主張\] LLaVA-Bench 60画像に対するvqa_ppl_testでmm_device_do_normalize=True/FalseともにvLLM PPL 13.032313、HF PPL 13.042192、相対差-0.0757%（[出典](https://github.com/vllm-project/vllm/pull/75973)）。
- \[独立再現\] 未確認（独立ソースによる再現報告なし）。

### C. 負の情報

- 未マージ（open）。

### D. 未確認事項

- 収録リリースバージョン
- 第三者による独立再現の有無

### E. 次の確認

PR #75973のマージおよび収録リリースを確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/75973](https://github.com/vllm-project/vllm/pull/75973) · 確認 2026-12-21T10:30:28+09:00 — PR状態はopen（未マージ）。HCXVisionV2ForCausalLMへのmm_device_do_normalize対応と、120GB以上のGPU環境でのvqa_ppl_test結果（vLLM PPL 13.032313、HF PPL 13.042192）を確認。

## 🆕 NEW · \[KV Offload\] Support KVCR NIXL SSD Pooling G3 configuration

**🔵 要検討** · 検証完了

### A. 更新内容と判定

KVCR二次ティアにNIXL SSD Pooling（ssd_pooling_g3）をG3バックエンドとして追加し、ローカルDPランクごとのストレージターゲット選択をサポートするvLLM PR（open、未マージ）。

**判定理由：** \[事実\] PR #75983はopenかつ未マージで、KVCR commit 4569fbfd・Python 3.12.3環境でティアテスト64件がパスし、サービングベンチマーク成功が報告されているがコマンドと生出力はpendingである（[出典](https://github.com/vllm-project/vllm/pull/75983)）。\[推論\] KVオフロードのSSD Pooling G3対応として機能拡張の価値がある一方、B200環境での初期エラー報告もあるためベンチマーク詳細と安定性を確認する必要がある。

**評価環境：** 対象: vLLM KV Offload（KVCR、NIXL SSD Pooling、Python 3.12.3、vLLM 3553aaeae0eb7f8f1ba2a02f1c9cd99156baee68、KVCR 4569fbfd）。モデル固有項目は該当なし。

### B. 性能報告と再現状況

- \[投稿者の主張\] フォーカスされたティアスイートで64 passed, 16 warnings in 0.08s。vLLM/KVCR/Dynamo/SSD Poolingでのサービングベンチマーク成功を確認済み（コマンドと生出力はpending）（[出典](https://github.com/vllm-project/vllm/pull/75983)）。
- \[独立再現\] 未確認（独立ソースによる再現報告なし）。

### C. 負の情報

- 未マージ（open）であり、サービングベンチマークのコマンドと生出力がpending。
- 別環境のB200セットアップでの初期実行時にローカルSSDエラーおよびNOT_FOUNDによるピア読み取りストールが発生したとの報告あり（[出典](https://github.com/vllm-project/vllm/pull/75983)）。

### D. 未確認事項

- サービングベンチマークのコマンド・条件・生出力
- 収録リリースバージョン
- 第三者による独立再現の有無

### E. 次の確認

PR #75983のベンチマーク詳細の公開、B200等での不具合解消状況、およびマージ可否を確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/75983](https://github.com/vllm-project/vllm/pull/75983) · 確認 2026-12-21T10:30:28+09:00 — PR状態はopen（未マージ）。ssd_pooling_g3追加内容、ティアテスト64件パス、サービングベンチマークpendingおよびB200での初期エラー報告を確認。

## 🆕 NEW · \[Bugfix\]\[Model Loader\] Seed dummy weights by parameter name and global expert ID

**🔵 要検討** · 検証完了

### A. 更新内容と判定

DummyModelLoaderでダミー重みのシードをパラメータのフルパス名とグローバルエキスパートIDから生成するように修正するvLLM PR（open、未マージ、Fixes #75939）。

**判定理由：** \[事実\] PR #75993はopenかつ未マージであり、従来の固定シード1234による同形状レイヤーやEP構成での重み重複を解消する修正内容が記載されている（[出典](https://github.com/vllm-project/vllm/pull/75993)）。\[推論\] MoE/EP構成におけるダミー重みローダーの再現性・一意性に関する明確なバグ修正であり、マージ状況を確認する価値がある。

**評価環境：** 対象: vLLM Model Loader（DummyModelLoader、MoE / Expert Parallel構成）。モデル固有項目は該当なし。テスト・ベンチマーク環境は未確認。

### B. 性能報告と再現状況

- \[投稿者の主張\] blake2bでパラメータフルパス名から64bitシードを導出し、グローバルエキスパートIDでスライスをシードすることでEP構成での重複を解消（[出典](https://github.com/vllm-project/vllm/pull/75993)）。
- \[独立再現\] 未確認（独立ソースによる再現報告なし）。

### C. 負の情報

- 未マージ（open）。

### D. 未確認事項

- テスト実行結果と評価環境
- 収録リリースバージョン
- 第三者による独立再現の有無

### E. 次の確認

PR #75993のテスト結果、マージ状況および収録リリースを確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/75993](https://github.com/vllm-project/vllm/pull/75993) · 確認 2026-12-21T10:30:28+09:00 — PR状態はopen（未マージ）。Issue #75939対応としてDummyModelLoaderのシード生成をフルパス名・グローバルエキスパートIDベースに変更する内容を確認。

## 🆕 NEW · \[Attention\] Support nvfp4_4over6 KV cache on FlashInfer FA2 path

**🔵 要検討** · 検証完了

### A. 更新内容と判定

FlashInfer FA2パス（SM80、SM90、SM120）でnvfp4_4over6 KVキャッシュをサポートするvLLM PR（open、未マージ）。

**判定理由：** \[事実\] PR #75999はopenかつ未マージであり、pytest 4件のパスとA100 80GB上でのsupports_kv_cache_dtype("nvfp4_4over6")=Trueおよびnvfp4との量子化出力差分（16169 / 73728 bytes, 21.93%）が報告されている（[出典](https://github.com/vllm-project/vllm/pull/75999)）。\[推論\] SM80/SM90/SM120向けKVキャッシュ量子化形式のサポート拡大として具体的な動作確認があり、マージ状況を確認する価値がある。

**評価環境：** 対象: vLLM Attention（FlashInfer FA2パス、SM80/SM90/SM120、FlashInfer 0.7.7、A100 80GBで動作確認）。モデル固有項目は該当なし。

### B. 性能報告と再現状況

- \[投稿者の主張\] pytest tests/v1/attention/test_backend_per_kind.py -k kv_cache_dtype_recipeが4件パス。A100 80GB上でnvfp4_4over6とnvfp4で異なる量子化出力バイト列（16169 / 73728 bytes, 21.93%）を確認（[出典](https://github.com/vllm-project/vllm/pull/75999)）。
- \[独立再現\] 未確認（独立ソースによる再現報告なし）。

### C. 負の情報

- 未マージ（open）。

### D. 未確認事項

- 実モデルでの精度・スループット評価結果
- 収録リリースバージョン
- 第三者による独立再現の有無

### E. 次の確認

PR #75999のマージ状況および収録リリースを確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/75999](https://github.com/vllm-project/vllm/pull/75999) · 確認 2026-12-21T10:30:28+09:00 — PR状態はopen（未マージ）。FlashInfer FA2パスでのnvfp4_4over6 KVキャッシュ対応と、pytest 4件パス・A100 80GBでの動作確認結果を確認。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
