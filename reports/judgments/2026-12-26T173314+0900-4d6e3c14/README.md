# 検証レポート

**更新：2026-12-26 17:35:55 JST**

[最新の検証](../../README.md)

## New · \[Bugfix\]\[Model Loader\] Reject a layerwise reload that misses a stacked-parameter shard

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] vLLMのレイヤー単位の重み再読み込みで、結合パラメータの構成要素が欠けている場合にValueErrorを送出する修正案。PRは未マージ。[出典](https://github.com/vllm-project/vllm/pull/77967) （2026-12-26）

**判定理由：** \[推論\] 不完全な重みを正常に読み込んだように見せる問題を防ぐため、推論サービスの重み更新時の信頼性向上に価値がある。根拠は投稿者の欠損再現と修正後のテスト結果。

**評価環境：** \[事実\] 投稿者はmacOSのローカル補助プラグインを使用し、CUDA_VISIBLE_DEVICES=""、VLLM_TARGET_DEVICE=cpu、HF_HUB_OFFLINE=1でpytestを実行。[出典](https://github.com/vllm-project/vllm/pull/77967) （2026-12-26）

### B. 性能報告と再現状況

- \[事実\] 投稿者はtest_stacked_shard_tracking.pyで修正前に1 failed, 16 deselected, 1 warning in 1.63s、修正後に17 passed, 1 warning in 2.04sと報告。[出典](https://github.com/vllm-project/vllm/pull/77967) （2026-12-26）
- \[事実\] 投稿者はtest_reload_lifecycle.pyで6 passed、test_load_plan.pyとtest_direct_reload.pyで135 passedと報告。[出典](https://github.com/vllm-project/vllm/pull/77967) （2026-12-26）
- \[事実\] 第三者による再現は未確認。[出典](https://github.com/vllm-project/vllm/pull/77967) （2026-12-26）

### C. 不具合・制約・注意点

- \[事実\] 投稿者によると、従来は欠損部分がゼロまたは未初期化の状態で反映されてもreload_weightsが正常終了する場合がある。[出典](https://github.com/vllm-project/vllm/pull/77967) （2026-12-26）
- \[事実\] test_reload.pyでは18 failed, 70 passed, 33 skipped, 1 xfailed。投稿者は修正前にも同じ失敗があり、モデルファイル不足とCUDAビルドの欠如が原因と説明。[出典](https://github.com/vllm-project/vllm/pull/77967) （2026-12-26）

### D. 未確認事項

- \[事実\] 収録リリース、GPUでの動作、推論性能、第三者による再現、利用者による実測は未確認。
- \[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。
- \[事実\] 撤回項目は該当なし。

### E. 次に確認すること

\[推論\] マージと収録リリースを追跡し、同一モデルで正常な再読み込みと構成要素が欠けた再読み込みを比較する。量子化モデルでも過去の読み込み記録が欠損を隠さないことを確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/77967](https://github.com/vllm-project/vllm/pull/77967) · 確認 2026-12-26T08:34:16Z — \[事実\] Open。欠損検出、読み込み記録の初期化、CPU回帰テスト、既存のテスト失敗を確認。

## New · b13719

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] llama.cpp b13719は、SYCLのFlash Attentionで共有マスクを走査する際にsequence % ne33を使う修正を収録。PR #35355はマージ済み。[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13719) [出典](https://github.com/ggml-org/llama.cpp/commit/525dba5) [出典](https://github.com/ggml-org/llama.cpp/pull/35355) （2026-12-26）

**判定理由：** \[推論\] 共有マスクを使う複数シーケンスの推論で計算結果が誤る可能性があり、投稿者が回帰テストの改善を報告しているため、対象条件で出力の正確性を実測する価値がある。

**評価環境：** \[事実\] Intel Arc Pro B70（Battlemage BMG-G31）、oneAPI 2026.2、Ubuntu 24.04、kernel 6.17、SYCL0でFLASH_ATTN_EXT、llama-perplexity、llama-benchを評価。[出典](https://github.com/ggml-org/llama.cpp/pull/35355) （2026-12-26）

### B. 性能報告と再現状況

- \[事実\] 投稿者のFLASH_ATTN_EXTテストは修正前4705/4707 tests passed、修正後4707/4707 tests passed。共有マスクのケースが改善した。[出典](https://github.com/ggml-org/llama.cpp/pull/35355) （2026-12-26）
- \[事実\] 投稿者はllama-perplexityの結果に変化がなく、速度差も測定のばらつきの範囲内と報告。[出典](https://github.com/ggml-org/llama.cpp/pull/35355) （2026-12-26）
- \[事実\] 第三者による再現は未確認。[出典](https://github.com/ggml-org/llama.cpp/pull/35355) （2026-12-26）

### C. 不具合・制約・注意点

- \[事実\] 修正前はmask-&gt;ne\[3\] == 1かつQ-&gt;ne\[3\] &gt; 1の場合、先頭以外のシーケンスがマスクの範囲外を読み、処理すべきキーを飛ばす可能性があった。[出典](https://github.com/ggml-org/llama.cpp/pull/35355) （2026-12-26）
- \[事実\] 投稿者はCI全体を実行していない。llama-perplexityでは各シーケンスが別のマスクを使うため、今回の不具合を直接評価できない。[出典](https://github.com/ggml-org/llama.cpp/pull/35355) （2026-12-26）

### D. 未確認事項

- \[事実\] 他のSYCLデバイスでの正確性、第三者による再現、利用者による実測は未確認。
- \[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。
- \[事実\] 撤回項目は該当なし。

### E. 次に確認すること

\[推論\] 同一SYCL環境で修正前後のmask_sharedケースを実行し、CPU参照結果との誤差を確認する。共有マスクと個別マスクの条件を分けて速度も記録する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13719](https://github.com/ggml-org/llama.cpp/releases/tag/b13719) · 確認 2026-12-26T08:34:16Z — \[事実\] b13719のタグとコミット525dba5を確認。
- [https://github.com/ggml-org/llama.cpp/commit/525dba5](https://github.com/ggml-org/llama.cpp/commit/525dba5) · 確認 2026-12-26T08:34:16Z — \[事実\] PR #35355との対応とSYCLのマスク位置計算の変更を確認。
- [https://github.com/ggml-org/llama.cpp/pull/35355](https://github.com/ggml-org/llama.cpp/pull/35355) · 確認 2026-12-26T08:34:16Z — \[事実\] Merged。共有マスクの不具合、評価環境、修正前後のテスト結果を確認。

## New · b13718

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] llama.cpp b13718はSYCLのGGML_OP_FLASH_ATTN_EXTでkv_rows（src\[5\]）に対応。PR #33487はマージ済み。[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13718) [出典](https://github.com/ggml-org/llama.cpp/pull/33487) （2026-12-26）

**判定理由：** \[推論\] 投稿者は長文処理の高速化を報告したが、別のモデルと追加変更を使った第三者の測定には低速化やNaNの報告もある。長文処理の速度と計算の正確性を分けて実測する必要がある。

**評価環境：** \[事実\] 投稿者はIntel Arc Pro B70、SYCL、Muse-Glimmer-30B Q6_K_L、llama-benchの-fa 1で評価し、mtp-benchではDFlash2を併用。第三者は2x Arc Pro B70、Ubuntu 26.04.1、oneAPI 2026.2、Qwen4-35B-A3B、v1.1.1に#33487と#33697を適用して評価。[出典](https://github.com/ggml-org/llama.cpp/pull/33487) （2026-12-26）

### B. 性能報告と再現状況

- \[事実\] 投稿者のllama-benchではpp2048 @ d65512が697.97から752.76 t/s（+7.86%）、pp8192 @ d65512が785.35から847.88 t/s（+7.96%）。[出典](https://github.com/ggml-org/llama.cpp/pull/33487) （2026-12-26）
- \[事実\] 投稿者の短文条件ではpp2048が1377.62から1390.85 t/s（+0.96%）、pp8192が1322.71から1316.68 t/s（-0.46%）。[出典](https://github.com/ggml-org/llama.cpp/pull/33487) （2026-12-26）
- \[事実\] 投稿者のmtp-benchではwall_s_totalが32.12 sから28.93 s（-9.92%）。CPUとの比較テストは104/104 casesに合格。[出典](https://github.com/ggml-org/llama.cpp/pull/33487) （2026-12-26）
- \[事実\] 第三者による別条件の測定は単独ソース。191,660-token promptでは620から566 t/s、待機中の192kスロットと並行する3スロットでは28.1-29.6から29.7-30.6 t/s per slotと報告。[出典](https://github.com/ggml-org/llama.cpp/pull/33487) （2026-12-26）
- \[推論\] 第三者はモデル、GPU構成、適用パッチが異なるため、投稿者の高速化率について第三者による再現は未確認。[出典](https://github.com/ggml-org/llama.cpp/pull/33487) （2026-12-26）

### C. 不具合・制約・注意点

- \[事実\] 第三者の複合パッチ環境では106/108 tests passed。empty_slice=1のケースでSYCLがNaN、CPUが0を返した。[出典](https://github.com/ggml-org/llama.cpp/pull/33487) （2026-12-26）
- \[推論\] この報告だけでは、公開版b13718で同じ不具合が残っているか、#33487単独で発生するかは判断できない。[出典](https://github.com/ggml-org/llama.cpp/pull/33487) （2026-12-26）

### D. 未確認事項

- \[事実\] b13718単体でのempty_slice=1の結果、投稿者と同条件での第三者による再現、利用者による実測は未確認。
- \[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。
- \[事実\] 撤回項目は該当なし。

### E. 次に確認すること

\[推論\] 同一GPUとモデルで変更前後を比較し、-kvu、--parallel、コンテキスト長、DFlash2の有無を記録する。empty_slice=1のCPU参照結果との一致を確認してから、プロンプト処理速度と総所要時間を測る。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13718](https://github.com/ggml-org/llama.cpp/releases/tag/b13718) · 確認 2026-12-26T08:34:16Z — \[事実\] b13718はコミット5595b90で、SYCLのkv_rows対応とPR #33487を明記。
- [https://github.com/ggml-org/llama.cpp/pull/33487](https://github.com/ggml-org/llama.cpp/pull/33487) · 確認 2026-12-26T08:34:16Z — \[事実\] Merged。投稿者のベンチマーク表と第三者による複合パッチ環境の測定、NaN報告を確認。

## New · \[Bugfix\]\[Tool Parser\] Support self-closing DeepSeek DSML invoke tags

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] vLLMのDeepSeek向けPython・Rustパーサーで、自己終了形式のDSML invokeタグをストリーミングと非ストリーミングの両方で処理する修正案。PRは未マージ。[出典](https://github.com/vllm-project/vllm/pull/77958) （2026-12-26）

**判定理由：** \[推論\] 引数のないツール呼び出しの消失や後続呼び出しとの混同を防げるため、ツールを使う推論サービスで検討する価値がある。根拠は投稿者の修正前後の回帰テスト。

**評価環境：** \[事実\] 投稿者はローカル環境でPythonのpytestとRustのcargo test --locked --offline -p vllm-parser --libを実行。Python側はV3.2、V4、V4.1とV4 HTTP derenderを評価。ハードウェアは未確認。[出典](https://github.com/vllm-project/vllm/pull/77958) （2026-12-26）

### B. 性能報告と再現状況

- \[事実\] 投稿者は修正前の追加テストで5 failed, 5 passed in 5.57sと報告。[出典](https://github.com/vllm-project/vllm/pull/77958) （2026-12-26）
- \[事実\] 投稿者は修正後にPythonで242 passed in 5.71s、Rustで776 passed、0 failedと報告。[出典](https://github.com/vllm-project/vllm/pull/77958) （2026-12-26）
- \[事実\] 第三者による再現は未確認。[出典](https://github.com/vllm-project/vllm/pull/77958) （2026-12-26）

### C. 不具合・制約・注意点

- \[事実\] 投稿者によると、修正前は自己終了形式の呼び出しが失われ、V4では終了記号の前に空白がある場合に後続のget_weatherとツール名が結合されるケースがあった。[出典](https://github.com/vllm-project/vllm/pull/77958) （2026-12-26）

### D. 未確認事項

- \[事実\] 収録リリース、実モデルを使った推論速度、第三者による再現、利用者による実測は未確認。
- \[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。
- \[事実\] 撤回項目は該当なし。

### E. 次に確認すること

\[推論\] マージと収録リリースを追跡し、終了記号前の空白の有無、後続呼び出しの有無、ストリーミングの有無を組み合わせて、ツール名と引数が正しく分離されるか確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/77958](https://github.com/vllm-project/vllm/pull/77958) · 確認 2026-12-26T08:34:16Z — \[事実\] Open。DeepSeek DSMLの自己終了タグ対応、PythonとRustのテスト範囲、修正前後の結果を確認。

## New · sycl : support F16 input in POOL_1D and POOL_2D

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] llama.cppのSYCLバックエンドでPOOL_1DとPOOL_2DのF16入力をサポートし、カーネルが読み取れない型をsupports_opで拒否する修正案。PRは未マージ。[出典](https://github.com/ggml-org/llama.cpp/pull/35919) （2026-12-26）

**判定理由：** \[推論\] 投稿者が既存のF16入力での異常終了と修正後の演算テスト合格を報告しており、プーリングを使うモデルのSYCL対応を改善する可能性がある。

**評価環境：** \[事実\] Intel Arc Pro B70、Level Zero、oneAPI 2026.2、SYCL0でtest-backend-opsを演算別に実行。[出典](https://github.com/ggml-org/llama.cpp/pull/35919) （2026-12-26）

### B. 性能報告と再現状況

- \[事実\] 投稿者はPOOL_1Dで246/246 tests passed、POOL_2Dで155/155 tests passedと報告。F16入力の最大プーリングを検証するテストも追加。[出典](https://github.com/ggml-org/llama.cpp/pull/35919) （2026-12-26）
- \[事実\] 第三者による再現は未確認。[出典](https://github.com/ggml-org/llama.cpp/pull/35919) （2026-12-26）

### C. 不具合・制約・注意点

- \[事実\] 投稿者によると、修正前はsupports_opがすべての型を受け入れる一方でカーネルはF32しか読めず、F16のテストで異常終了した。[出典](https://github.com/ggml-org/llama.cpp/pull/35919) （2026-12-26）
- \[事実\] 投稿者の環境では修正の有無にかかわらず、BF16出力のIM2COLで停止するためtest-backend-ops全体は完走していない。[出典](https://github.com/ggml-org/llama.cpp/pull/35919) （2026-12-26）

### D. 未確認事項

- \[事実\] 収録リリース、実モデルでの動作と速度、メモリ使用量、第三者による再現、利用者による実測は未確認。
- \[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。
- \[事実\] 撤回項目は該当なし。

### E. 次に確認すること

\[推論\] マージと収録リリースを追跡し、同一SYCL環境でF16とF32のプーリング結果をCPU参照値と照合する。IM2COLの停止は別の問題として切り分ける。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/35919](https://github.com/ggml-org/llama.cpp/pull/35919) · 確認 2026-12-26T08:34:16Z — \[事実\] Open。F16入力対応、型判定の変更、Arc Pro B70での演算別テストと全体テストの制約を確認。

## 検証データと実行記録

[入力データ](input.json) · [取得したメタデータ](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果（JSON）](result.json) · [実行記録](manifest.json)
