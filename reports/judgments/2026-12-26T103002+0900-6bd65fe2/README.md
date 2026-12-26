# 検証レポート

**更新：2026-12-26 10:30:34 JST**

[最新の検証](../../README.md)

## New · model/parsers: treat closed undeclared GLM tool calls as literal content

**🔵 要検討** · 検証完了

### A. 更新内容と判定

ollama/ollamaのPR #20902（open、未マージ）。GLM46Parser/GLM47Parser/glm53Parserで共有するGLM46Parser.Addにおいて、tools宣言時に未宣言ツール名の閉じた&lt;tool_call&gt;...&lt;/tool_call&gt;が出力された場合、無効なapi.ToolCallではなくリテラルコンテンツとして出力する修正と回帰テストTestGLMClosedUndeclaredToolを追加（Fixes #20837）。

**判定理由：** 事実として、未宣言ツール呼び出しを無効なapi.ToolCallとして返す不具合の修正PRがopen状態である（[出典](https://github.com/ollama/ollama/pull/20902)）。推論として、GLM-4.6/4.7/5.3でのツール呼び出しの安定性に直結するため、マージ・リリース動向を追う価値がある。

**評価環境：** 対象: ollama/ollama model/parsers（glm-4.6, glm-4.7, glm-5.3向け）。PR本文にOS・Goバージョン・ハードウェア情報の記載なし。

### B. 性能報告と再現状況

- 投稿者の主張: tools宣言時（len(tools) &gt; 0）にfunctionNameが未宣言の場合errUndeclaredGLMToolを返し、閉じた&lt;tool_call&gt;スパンをリテラルコンテンツとして扱う。EOFで切り詰められた呼び出しのvalidateFinalGLM46ToolCallの厳格動作は維持する（[出典](https://github.com/ollama/ollama/pull/20902)）
- 投稿者の主張: go test -v -run TestGLMClosedUndeclaredTool ./model/parsers/... および go test ./model/parsers/... でテストを実施（[出典](https://github.com/ollama/ollama/pull/20902)）
- 第三者による再現: 未調査（独立ソース未確認）

### C. 負の情報

- PRはopen（未マージ）であり、リリースへの収録は未確認。
- モデル重み・ライセンス・商用利用可否・量子化版・ベンチマーク値はランタイムPRのため該当なし。

### D. 未確認事項

- テスト実行環境のOS・Goバージョン・ハードウェア詳細
- テスト結果の件数・成否ログ
- 第三者による再現報告の有無
- マージ予定・収録リリース番号

### E. 次の確認

PRのマージ有無および#20837の解決状況を確認し、GLM系モデルのtool call利用環境での再現テストを行う。

### 出典

- [https://github.com/ollama/ollama/pull/20902](https://github.com/ollama/ollama/pull/20902) · 確認 2026-12-26T10:30:13+09:00 — state=open, merged=false。parseGLM46ToolCallでerrUndeclaredGLMToolを返し、GLM46Parser.Addで閉じた&lt;tool_call&gt;をリテラルコンテンツとして出力する修正とTestGLMClosedUndeclaredToolの追加を確認。

## New · \[Bugfix\] Use int64 index arithmetic in qkv_padded_fp8_quant Triton kernel

**🟢 要実測** · 検証完了

### A. 更新内容と判定

vllm-project/vllmのPR #77834（open、未マージ）。vllm/kernels/triton/qkv_padded_fp8_quant.pyのポインタオフセット計算をint32からtl.int64へ昇格し、長シーケンスやstride/interleaved QKVビューでのint32オーバーフローによるcudaErrorIllegalAddressを修正（Fixes #72477）。回帰テストをtests/kernels/core/test_vit_fp8_quant.pyに追加。

**判定理由：** 事実として、int32オーバーフローによる不正メモリアクセスの修正とmemcheck結果が報告されているが未マージである（[出典](https://github.com/vllm-project/vllm/pull/77834)）。推論として、int64演算への変更に伴うオーバーヘッドや他GPUアーキテクチャでの再現確認が必要。

**評価環境：** RTX 5880 Ada (sm_89), PyTorch 2.15.0+cu132, Triton 3.9.0。バックエンド: CUDA / Triton。

### B. 性能報告と再現状況

- 投稿者の主張: compute-sanitizer --tool memcheck（PYTORCH_NO_CUDA_MEMORY_CACHING=1）で、as_strided overflow（S=2050, stride=2^20）がbaseline 82 errors -&gt; fixed 0 errors、Contiguous S=838862がbaseline 42 errors -&gt; fixed 0 errors、Interleaved QKV S=310691がbaseline 82 errors -&gt; fixed 0 errors（[出典](https://github.com/vllm-project/vllm/pull/77834)）
- 投稿者の主張: pytest tests/kernels/core/test_vit_fp8_quant.py -vでbaseline 2 failed, 23 passed (44.08 s)からfixed 25 passed, 0 failed（[出典](https://github.com/vllm-project/vllm/pull/77834)）
- 第三者による再現: 未調査（独立ソース未確認）

### C. 負の情報

- PRはopen（未マージ）であり、リリースへの収録は未確認。
- モデル重み・ライセンス・商用利用可否・量子化版・汎用ベンチマーク値はランタイムPRのため該当なし。

### D. 未確認事項

- int64化によるカーネル実行速度への影響
- RTX 5880 Ada以外のGPUアーキテクチャでの動作
- 第三者による再現報告の有無
- マージ予定・収録リリース番号

### E. 次の確認

マージ状況を確認し、長シーケンスまたはFP8量子化ViT/QKVを利用するGPU環境で性能影響およびオーバーフロー解消を実測する。

### 出典

- [https://github.com/vllm-project/vllm/pull/77834](https://github.com/vllm-project/vllm/pull/77834) · 確認 2026-12-26T10:30:13+09:00 — state=open, merged=false。qkv_padded_fp8_quantのindex/offset計算をtl.int64へ昇格。RTX 5880 Adaでのmemcheckおよびpytest結果を確認。

## New · \[Docs\] Explain the Flat Model interface in vLLM

**🟡 保留** · 検証完了

### A. 更新内容と判定

vllm-project/vllmのPR #77837（open、未マージ）。vLLMにおけるFlat Modelインターフェースの設計意図・バックエンドごとのKV cache更新やmHC fusionの違いを説明するドキュメントページを追加。3つのASCII図とモデル登録ガイドからのリンクを含む。

**判定理由：** 事実として、本PRは設計ドキュメントの追加のみでありコード変更や性能測定を含まない（[出典](https://github.com/vllm-project/vllm/pull/77837)）。推論として、直ちに実測や検証を進める優先度は低いため保留とする。

**評価環境：** CPU（DeepSeek V4 registry import testおよびドキュメントビルド）。GPUカーネル未実行。

### B. 性能報告と再現状況

- 投稿者の主張: DeepSeek V4を例に、NVIDIAとIntel XPUでのKV cache更新やmHC fusionの境界をASCII図で解説し、#42770の設計目標と現行実装を結びつけた（[出典](https://github.com/vllm-project/vllm/pull/77837)）
- 投稿者の主張: pre-commitとドキュメントビルドが通過し、CPUでDeepSeek V4 registry import testが通過。GPUカーネルは未実行（[出典](https://github.com/vllm-project/vllm/pull/77837)）
- 第三者による再現: 該当なし（ドキュメント変更のみ）

### C. 負の情報

- PRはopen（未マージ）。GPUカーネルの実行確認は行われていない。
- 実行コード・性能・モデル重み・ライセンスへの変更なし。

### D. 未確認事項

- マージ予定・ドキュメント公開URL
- 関連PR（#42770, #44144, #52737）の最新ステータス

### E. 次の確認

ドキュメントのマージ後、マルチバックエンド（NVIDIA/ROCm/XPU）向けモデル実装を参照する必要がある場合に確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/77837](https://github.com/vllm-project/vllm/pull/77837) · 確認 2026-12-26T10:30:14+09:00 — state=open, merged=false。Flat Modelインターフェースのドキュメント追加PR。GPUカーネルは未実行、CPUでのimport testとdoc build通過を確認。

## New · \[Bugfix\]\[Quantization\] Handle partial tiles in CUDA AWQ dequantization

**🟢 要実測** · 検証完了

### A. 更新内容と判定

vllm-project/vllmのPR #77842（open、未マージ）。CUDA AWQ dequantizerがpartial packed tileを持つ連続FP16重み（例: K=128, N=72, G=64）で誤った値を返す不具合を修正。aligned shapesでは既存の2Dデフォルトlaunchを維持し、partial tilesや過大なgrid高さでは実際の幅で線形インデックス計算を行い最終タイルをpredicateする。

**判定理由：** 事実として、CUDA AWQ dequantizerのサイレントな数値誤りを修正するPRがopen状態である（[出典](https://github.com/vllm-project/vllm/pull/77842)）。推論として、量子化モデルの推論精度に直結する不具合修正であり、フルビルド・他GPUでの動作と性能確認が有用。

**評価環境：** RTX 3050 Laptop (SM86), WSL2, Python 3.12.3, torch 2.14.0+cu130, NVCC 13.0.88。対象: native CUDA AWQ dequantization。

### B. 性能報告と再現状況

- 投稿者の主張: 修正前はK=128, N=72, G=64などでscales/zerosの読み取り位置を誤り、出力の一部が未書き込みのままサイレントに誤値を返す（[出典](https://github.com/vllm-project/vllm/pull/77842)）
- 投稿者の主張: packed幅8未満・超、不完全な行、長い単一列ケースについて既存のPyTorchリファレンスでテスト済み（[出典](https://github.com/vllm-project/vllm/pull/77842)）
- 第三者による再現: 未調査（独立ソース未確認）

### C. 負の情報

- PRはopen（未マージ）であり、リリースへの収録は未確認。
- フルビルドではなくnative AWQ翻訳単位などのターゲットビルドでの検証。

### D. 未確認事項

- フルビルド・全体テストスイートの結果
- RTX 3050 Laptop (SM86)以外のGPUでの動作
- 第三者による再現報告の有無
- マージ予定・収録リリース番号

### E. 次の確認

マージ状況を確認し、AWQ FP16量子化モデルでpartial tile形状を含む構成において精度・速度を確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/77842](https://github.com/vllm-project/vllm/pull/77842) · 確認 2026-12-26T10:30:14+09:00 — state=open, merged=false。partial tilesや過大なgrid高さに対して線形インデックス計算とpredicateを追加。RTX 3050 Laptop (SM86)でのターゲットビルド検証を確認。

## New · \[Bugfix\]\[Quantization\] Validate CUDA AWQ GEMM groups along the input dimension

**🟢 要実測** · 検証完了

### A. 更新内容と判定

vllm-project/vllmのPR #77843（open、未マージ）。CUDA AWQ GEMMで出力幅Nに対するN % G検証を行っていた不具合を修正し、スケール行数による入力次元Kの均等分割を検証するように変更。64列・128列カーネルのテストを追加。

**判定理由：** 事実として、バッチサイズ255等でValueErrorが発生する次元検証バグの修正PRがopen状態である（[出典](https://github.com/vllm-project/vllm/pull/77843)）。推論として、#77842と合わせてCUDA AWQの安定性向上に重要であり、実環境での再現・確認が推奨される。

**評価環境：** RTX 3050 Laptop (SM86), WSL2, Python 3.12.3, torch 2.14.0+cu130, NVCC 13.0.88。対象: native CUDA AWQ GEMM。

### B. 性能報告と再現状況

- 投稿者の主張: K=512, N=128, group size 256のFP16 AutoAWQ（native CUDA）で256トークンは動作するが255トークンでValueError: OC is not multiple of Group sizeが発生していた（[出典](https://github.com/vllm-project/vllm/pull/77843)）
- 投稿者の主張: 64列・128列カーネルの両方でone-hot活性化を用いたテストを実施（[出典](https://github.com/vllm-project/vllm/pull/77843)）
- 第三者による再現: 未調査（独立ソース未確認）

### C. 負の情報

- PRはopen（未マージ）であり、リリースへの収録は未確認。
- フルビルドではなくnative AWQ翻訳単位などのターゲットビルドでの検証。

### D. 未確認事項

- フルビルド・全体テストスイートの結果
- RTX 3050 Laptop (SM86)以外のGPUでの動作
- 第三者による再現報告の有無
- マージ予定・収録リリース番号

### E. 次の確認

マージ状況を確認し、AWQ FP16量子化モデルで255トークンなどawq_gemm経路を通るバッチサイズでの動作・精度を実測する。

### 出典

- [https://github.com/vllm-project/vllm/pull/77843](https://github.com/vllm-project/vllm/pull/77843) · 確認 2026-12-26T10:30:14+09:00 — state=open, merged=false。CUDA AWQ GEMMのグループ検証をN % Gからスケール行数によるKの分割検証へ修正。RTX 3050 Laptop (SM86)でのターゲットビルド検証を確認。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
