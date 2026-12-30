# 検証レポート

**更新：2026-12-30 10:31:11 JST**

[最新の検証](../../README.md)

## New · \[Docs\] Add LFM2-2.6B to batch invariance tested models

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] docs/features/batch_invariance.md に1行を追加し、密モデル LiquidAI/LFM2-2.6B（22 ShortConv層 + 8 full-attention層）を batch invariance 検証済みモデル一覧の LFM2 (Dense) に追記する未マージPR（[出典](https://github.com/vllm-project/vllm/pull/78847)、2026-12-30取得）。

**判定理由：** \[推論\] 根拠となるPR（[出典](https://github.com/vllm-project/vllm/pull/78847)）はドキュメント1行の変更にとどまるが、ShortConvを含む密モデルでの batch invariance 動作検証結果が記録されており、決定論的推論の対応状況を把握する上で追加検討する価値がある。未マージであり第三者による再現は未確認。

**評価環境：** \[事実\] NVIDIA GeForce RTX 5090 (SM 12.0, BF16, TP=1)、WSL2、Ubuntu 24.04、driver 621.47、Python 3.14.11、PyTorch 2.14.0+cu130、Triton 3.8.0、Transformers 5.27.1。vLLMコミット a072c124bf6ad490609466d358139f2653c2b32b、LiquidAI/LFM2-2.6B リビジョン 36ed799f7024ef169ba92ffe184821835e15cc66（[出典](https://github.com/vllm-project/vllm/pull/78847)、2026-12-30取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者による測定: tests/v1/determinism/test_batch_invariance.py を変更なしで実行し、23 passed, 3 skipped, 10 deselected, 81 warnings in 730.30s (0:12:10) と報告。FLASH_ATTN、TRITON_ATTN、FLEX_ATTENTION の各バックエンドで RMSNorm 2設定（計30回の混合バッチ試行）、BS=1 vs BS=32 のトークンとビット単位 logprob 一致、ragged chunked prefill、簡易生成を通過（[出典](https://github.com/vllm-project/vllm/pull/78847)、2026-12-30取得）。
- \[事実\] 投稿者による測定: CUDA での decode vs prefill テスト（FLASH_ATTN）で全64位置がビット単位で一致し、batch invariance 無効時の3つのネガティブコントロールでは3バックエンドすべてで 32/32 プロンプトに差分が出たと報告（[出典](https://github.com/vllm-project/vllm/pull/78847)、2026-12-30取得）。
- \[推論\] 第三者による再現は未確認（PRが2026-12-29作成のオープン状態で、独立した検証報告はPR本文に記載なし）。

### C. 不具合・制約・注意点

- \[事実\] 状態は open（未マージ）。収録リリースは未定（[出典](https://github.com/vllm-project/vllm/pull/78847)、2026-12-30取得）。
- \[事実\] 初回起動時に FlashInfer の JIT リンク段階で停止し、WSL ドライバと仮想環境の CUDA ランタイムをリンカから見えるようにした上で再実行したと記載されている（[出典](https://github.com/vllm-project/vllm/pull/78847)、2026-12-30取得）。
- \[事実\] 3件の skip は GDN 専用テスト、10件の deselect は他モデル固定ケースである（[出典](https://github.com/vllm-project/vllm/pull/78847)、2026-12-30取得）。

### D. 未確認事項

- マージ可否および収録予定の vLLM リリースバージョンは未確認。
- 第三者による再現の有無は未確認。
- モデルの重み・ライセンス原文の個別確認は今回未実施（本候補はランタイムのドキュメント更新PR）。

### E. 次に確認すること

PRのマージ状況と、他のGPUアーキテクチャや量子化設定での batch invariance テスト再現報告の有無を確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/78847](https://github.com/vllm-project/vllm/pull/78847) · 確認 2026-12-30T10:30:11+09:00 — open・未マージ。docs/features/batch_invariance.md に1行追加。RTX 5090 (SM 12.0, BF16, TP=1) で 23 passed, 3 skipped, 10 deselected の投稿者による検証結果を確認。

## New · \[Bugfix\] Clear error for unsupported zero_expert_type

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\] vllm/model_executor/layers/fused_moe/fused_moe.py の zero_experts_compute_triton で、identity 以外の zero_expert_type に対し UnboundLocalError ではなく ValueError を送出するよう修正し、tests/kernels/moe/test_zero_expert_moe.py に zero と half のテストを追加する未マージPR。Fixes #76427（[出典](https://github.com/vllm-project/vllm/pull/78844)、2026-12-30取得）。

**判定理由：** \[推論\] 根拠となるPR（[出典](https://github.com/vllm-project/vllm/pull/78844)）は未サポート設定時のエラーメッセージを明確化する軽微な修正であり、zero や half の機能追加ではない。公開済み LongCat-Flash 設定は identity を使用するため通常運用への影響がなく、#49087 との競合可能性もあるため保留とする。

**評価環境：** \[事実\] RTX 2070、Python 3.13.12、vLLM 0.36.0 ビルド（コミット 6f6db86）に変更ファイルを上書きして単体テスト実行。エンドツーエンドのサービング実行はなし（[出典](https://github.com/vllm-project/vllm/pull/78844)、2026-12-30取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者による測定: pytest tests/kernels/moe/test_zero_expert_moe.py の結果、修正前は UnboundLocalError で 2 failed, 12 deselected in 1.59s、修正後は 12 passed, 2 skipped in 4.86s と報告（[出典](https://github.com/vllm-project/vllm/pull/78844)、2026-12-30取得）。
- \[推論\] 第三者による再現は未確認（PRが未マージかつ2026-12-29作成のため）。

### C. 不具合・制約・注意点

- \[事実\] 状態は open（未マージ）。#49087 が同じ関数を編集しており競合の可能性がある（[出典](https://github.com/vllm-project/vllm/pull/78844)、2026-12-30取得）。
- \[事実\] PRチェックリストの Design Fit / Testing and Validation / Code Quality and Style / Pull Request Contents が未チェック（[出典](https://github.com/vllm-project/vllm/pull/78844)、2026-12-30取得）。
- \[事実\] エンドツーエンドのサービング実行は行われていない（[出典](https://github.com/vllm-project/vllm/pull/78844)、2026-12-30取得）。

### D. 未確認事項

- マージ可否、#49087 との競合解消方針、収録予定リリースは未確認。
- 第三者による再現の有無は未確認。

### E. 次に確認すること

#49087 との統合状況とマージ有無を追う。通常の LongCat-Flash 利用では優先度は低い。

### 出典

- [https://github.com/vllm-project/vllm/pull/78844](https://github.com/vllm-project/vllm/pull/78844) · 確認 2026-12-30T10:30:11+09:00 — open・未マージ。2ファイル変更（+21/-4）。identity 以外の zero_expert_type で ValueError を送出。RTX 2070 上で単体テスト 12 passed, 2 skipped の報告を確認。

## New · docs : regenerate Metal op support table

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] Apple M4 Pro 上で test-backend-ops support --output csv -b MTL0 と scripts/create_ops_docs.py を実行し、docs/ops/Metal.csv と docs/ops.md を再生成する未マージPR（[出典](https://github.com/ggml-org/llama.cpp/pull/36240)、2026-12-30取得）。

**判定理由：** \[推論\] 根拠となるPR（[出典](https://github.com/ggml-org/llama.cpp/pull/36240)）により、Metal バックエンドの28演算（COL2IM_1D、CONV_2D_DW、LIGHTNING_INDEXER、MUL_MAT_W4A4、SWIGLU_CLAMP、TOP_K_MASK など）が対応表上で改善方向に更新されるため、Metal 対応状況を正確に把握する資料として検討価値がある。

**評価環境：** \[事実\] Apple M4 Pro、コミット 333ab2e26dcde7a169f85dade54aa1de3845265d、Release ビルド、-DGGML_METAL=ON（[出典](https://github.com/ggml-org/llama.cpp/pull/36240)、2026-12-30取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者による検証: 28個の演算が改善（no→full/partial または partial→full）し、test-backend-ops test -b MTL0 -o &lt;OP&gt; で全サポートケースが通過したと報告（例: LIGHTNING_INDEXER 301/301、ROPE_BACK 532/532、TOP_K_MASK 42/42）（[出典](https://github.com/ggml-org/llama.cpp/pull/36240)、2026-12-30取得）。
- \[推論\] 第三者による再現は未確認（PRが未マージかつ単一マシン Apple M4 Pro での再生成結果であるため）。

### C. 不具合・制約・注意点

- \[事実\] 状態は open（未マージ）。収録リリースは未定（[出典](https://github.com/ggml-org/llama.cpp/pull/36240)、2026-12-30取得）。
- \[事実\] 12個の演算（CLAMP、CONV_2D、DIAG、FILL、L2_NORM、NORM、POOL_1D、POOL_2D、ROLL、ROPE、SSM_CONV、SWIGLU_OAI）が full から partial に変更されている。投稿者によれば前回更新以降に追加されたテストケース（bf16、cwhn=1、noncontig_rows=1 等）に Metal が未対応なためであり、回帰ではないとされる（[出典](https://github.com/ggml-org/llama.cpp/pull/36240)、2026-12-30取得）。

### D. 未確認事項

- マージ可否および収録予定の llama.cpp リリースは未確認。
- Apple M4 Pro 以外の Apple Silicon 環境での Metal 演算サポート一致状況は未確認。
- 第三者による再現の有無は未確認。

### E. 次に確認すること

PRのマージ状況を確認し、Metal での bf16 や channels-last CONV_2D など未対応ケースが利用モデルに影響しないか確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/36240](https://github.com/ggml-org/llama.cpp/pull/36240) · 確認 2026-12-30T10:30:11+09:00 — open・未マージ。docs/ops.md と docs/ops/Metal.csv の2ファイル変更（+24871/-12793）。28演算が向上、12演算がテスト追加により full→partial へ変更。

## New · vulkan : support non-contiguous ARGMAX

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] ggml/src/ggml-vulkan/vulkan-shaders/argmax.comp と ggml/src/ggml-vulkan/ggml-vulkan.cpp を変更し、Vulkan バックエンドで非連続・非アライメントの ARGMAX テンソルに対応する未マージPR。連続かつアライメント済みのテンソルは従来の ggml_vk_topk 高速経路を維持し、それ以外を argmax_f32 に振り分ける。Related to #14909（[出典](https://github.com/ggml-org/llama.cpp/pull/36239)、2026-12-30取得）。

**判定理由：** \[推論\] 根拠となるPR（[出典](https://github.com/ggml-org/llama.cpp/pull/36239)）により、非連続テンソルでの CPU フォールバックを回避し ARGMAX の対応数が増える見込みだが、投稿者の検証は Intel 内蔵GPU 1機種のみであるため、他の Vulkan 環境での動作と性能を実測確認する必要がある。

**評価環境：** \[事実\] Vulkan0: Intel(R) Graphics (RPL-P), Mesa（[出典](https://github.com/ggml-org/llama.cpp/pull/36239)、2026-12-30取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者による検証: test-backend-ops -b Vulkan0 -o ARGMAX が 17/17 passed（non_cont=1、neg_inf=1 を含む）、COUNT_EQUAL が 4/4 passed、test-backend-ops support -b Vulkan0 -o ARGMAX が 10/12 から 12/12 SUPPORTED に改善（[出典](https://github.com/ggml-org/llama.cpp/pull/36239)、2026-12-30取得）。
- \[事実\] 投稿者による測定（test-backend-ops perf -b Vulkan0 -o ARGMAX）: ne=\[32,10,1,1\] は 3.55 us/run (0.35 GB/s) → 3.34 us/run (0.37 GB/s)、ne=\[1024,10,1,1\] は 9.99 us/run (3.82 GB/s) → 10.15 us/run (3.76 GB/s)、ne=\[32000,512,1,1\] は 5602.98 us/run (10.89 GB/s) → 5571.64 us/run (10.95 GB/s)、ne=\[200000,8,1,1\] は 427.28 us/run (13.95 GB/s) → 426.40 us/run (13.98 GB/s)（[出典](https://github.com/ggml-org/llama.cpp/pull/36239)、2026-12-30取得）。
- \[推論\] 第三者による再現は未確認（PRが未マージであり他のGPUでの報告記載なし）。

### C. 不具合・制約・注意点

- \[事実\] 状態は open（未マージ）。収録リリースは未定（[出典](https://github.com/ggml-org/llama.cpp/pull/36239)、2026-12-30取得）。
- \[事実\] ne=\[1024,10,1,1\] の測定値はベースライン 9.99 us/run から 10.15 us/run へわずかに悪化している（[出典](https://github.com/ggml-org/llama.cpp/pull/36239)、2026-12-30取得）。
- \[事実\] 入力は F32、出力は I32、行列（ggml_is_matrix）、および要素アライメント済みストライド（sizeof(float) / sizeof(int32_t) の倍数）という制約がある（[出典](https://github.com/ggml-org/llama.cpp/pull/36239)、2026-12-30取得）。

### D. 未確認事項

- マージ可否および収録予定の llama.cpp リリースは未確認。
- AMD/NVIDIA 等の別 Vulkan GPU・ドライバでの正当性と性能は未確認。
- 第三者による再現の有無は未確認。

### E. 次に確認すること

マージ後またはパッチ適用環境で、対象の Vulkan GPU 上で test-backend-ops -b Vulkan0 -o ARGMAX（正当性・support・perf）を実行し回帰がないか確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/36239](https://github.com/ggml-org/llama.cpp/pull/36239) · 確認 2026-12-30T10:30:11+09:00 — open・未マージ。2ファイル変更（+25/-18）。Intel(R) Graphics (RPL-P) / Mesa で ARGMAX 17/17 passed、support 10/12→12/12、perf 比較結果を確認。

## New · model : fix token types for BERT rerankers

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] src/models/bert.cpp を変更し、--pooling rank かつ WPM 語彙の BERT リランカーで各シーケンスの最初の \[SEP\] 以降のトークンに token type 1 を設定する未マージPR。batch や API の変更はない。Fixes #36237（[出典](https://github.com/ggml-org/llama.cpp/pull/36238)、2026-12-30取得）。

**判定理由：** \[推論\] 根拠となるPR（[出典](https://github.com/ggml-org/llama.cpp/pull/36238)）は BERT リランカーの /v1/rerank スコアと順位が誤る不具合を解消し、nDCG@10 を大きく改善させる重要な修正である。ただし投稿者は llama-server やテストスイートを実行していないため、実運用経路での実測確認が必要。

**評価環境：** \[事実\] CPU、F32 重み（ms-marco-MiniLM-L6-v2、ms-marco-TinyBERT-L2-v2、all-MiniLM-L6-v2）、F16 重み（jina-reranker-v1-tiny-en）。比較対象は transformers および llama.cpp b13805。llama_process() に format_prompt_rerank() のトークン配置を入力して評価（[出典](https://github.com/ggml-org/llama.cpp/pull/36238)、2026-12-30取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者による測定（nDCG@10、60 SciFact クエリ、BM25 top 20）: ms-marco-MiniLM-L6-v2 は transformers 0.624、b13805 0.439、本PR 0.624。ms-marco-TinyBERT-L2-v2 は transformers 0.596、b13805 0.118、本PR 0.596（[出典](https://github.com/ggml-org/llama.cpp/pull/36238)、2026-12-30取得）。
- \[事実\] 投稿者による測定（1200ペアにおける transformers との最大スコア差）: MiniLM は修正前 14.3 から修正後 0.014、TinyBERT は修正前 19.0 から修正後 0.008。RoBERTa 系の jina-reranker-v1-tiny-en はスコア同一、mean pooling の all-MiniLM-L6-v2 は最大差 1e-4 と報告（[出典](https://github.com/ggml-org/llama.cpp/pull/36238)、2026-12-30取得）。
- \[推論\] 第三者による再現は未確認（PRが未マージであり独立した検証報告の記載なし）。

### C. 不具合・制約・注意点

- \[事実\] 状態は open（未マージ）。収録リリースは未定（[出典](https://github.com/ggml-org/llama.cpp/pull/36238)、2026-12-30取得）。
- \[事実\] 投稿者は llama-server およびそのテストスイートを本変更で実行していない。また server テストに BERT リランカーがないため回帰テストは未追加（[出典](https://github.com/ggml-org/llama.cpp/pull/36238)、2026-12-30取得）。
- \[事実\] 同じ問題を扱った #21729 は4月以降非アクティブ（[出典](https://github.com/ggml-org/llama.cpp/pull/36238)、2026-12-30取得）。

### D. 未確認事項

- マージ可否および収録予定の llama.cpp リリースは未確認。
- llama-server の /v1/rerank エンドポイント経由および量子化重み（Q4_K_M 等）での動作・精度は未確認。
- 第三者による再現の有無は未確認。

### E. 次に確認すること

llama-server の /v1/rerank 経由で BERT リランカー（ms-marco-MiniLM-L6-v2 等）と RoBERTa 系リランカーの両方を実行し、スコアと順位が transformers と一致するか実測する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/36238](https://github.com/ggml-org/llama.cpp/pull/36238) · 確認 2026-12-30T10:30:11+09:00 — open・未マージ。src/models/bert.cpp を変更（+41/-2）。CPU での nDCG@10 改善（MiniLM 0.439→0.624、TinyBERT 0.118→0.596）および llama-server 未実行の記載を確認。

## 検証データと実行記録

[入力データ](input.json) · [取得したメタデータ](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果（JSON）](result.json) · [実行記録](manifest.json)
