# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-26 10:30:34 | 2026-12-26T10:30:14+09:00 | 2026-12-26T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 1件 | 3件 | 1件 | 0件 |

GitHub APIで全5件の未マージPR（ollama/ollama #20902、vllm-project/vllm #77834/#77837/#77842/#77843）を確認した。vLLMのCUDA/Tritonバグ修正3件（#77834, #77842, #77843）を要実測、OllamaのGLMツールコール修正1件（#20902）を要検討、vLLMのドキュメント追加1件（#77837）を保留とした。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [model/parsers: treat closed undeclared GLM tool calls as literal content](https://github.com/ollama/ollama/pull/20902) | ollama/ollamaのPR #20902（open、未マージ）。GLM46Parser/GLM47Parser/glm53Parserで共有するGLM46Parser.Addにおいて、tools宣言時に未宣言ツール名の閉じた&lt;tool_call&gt;...&lt;/tool_call… | 🔵 要検討 | 対象: ollama/ollama model/parsers（glm-4.6, glm-4.7, glm-5.3向け）。PR本文にOS・Goバージョン・ハードウェア情報の記載なし。 |
| New [\[Bugfix\] Use int64 index arithmetic in qkv_padded_fp8_quant Triton kernel](https://github.com/vllm-project/vllm/pull/77834) | vllm-project/vllmのPR #77834（open、未マージ）。vllm/kernels/triton/qkv_padded_fp8_quant.pyのポインタオフセット計算をint32からtl.int64へ昇格し、長シーケンスやstride/interleaved… | 🟢 要実測 | RTX 5880 Ada (sm_89), PyTorch 2.15.0+cu132, Triton 3.9.0。バックエンド: CUDA / Triton。 |
| New [\[Docs\] Explain the Flat Model interface in vLLM](https://github.com/vllm-project/vllm/pull/77837) | vllm-project/vllmのPR #77837（open、未マージ）。vLLMにおけるFlat Modelインターフェースの設計意図・バックエンドごとのKV cache更新やmHC fusionの違いを説明するドキュメントページを追加。3つのASCII図とモデル登録ガイド… | 🟡 保留 | CPU（DeepSeek V4 registry import testおよびドキュメントビルド）。GPUカーネル未実行。 |
| New [\[Bugfix\]\[Quantization\] Handle partial tiles in CUDA AWQ dequantization](https://github.com/vllm-project/vllm/pull/77842) | vllm-project/vllmのPR #77842（open、未マージ）。CUDA AWQ dequantizerがpartial packed tileを持つ連続FP16重み（例: K=128, N=72, G=64）で誤った値を返す不具合を修正。aligned shape… | 🟢 要実測 | RTX 3050 Laptop (SM86), WSL2, Python 3.12.3, torch 2.14.0+cu130, NVCC 13.0.88。対象: native CUDA AWQ de… |
| New [\[Bugfix\]\[Quantization\] Validate CUDA AWQ GEMM groups along the input dimension](https://github.com/vllm-project/vllm/pull/77843) | vllm-project/vllmのPR #77843（open、未マージ）。CUDA AWQ GEMMで出力幅Nに対するN % G検証を行っていた不具合を修正し、スケール行数による入力次元Kの均等分割を検証するように変更。64列・128列カーネルのテストを追加。 | 🟢 要実測 | RTX 3050 Laptop (SM86), WSL2, Python 3.12.3, torch 2.14.0+cu130, NVCC 13.0.88。対象: native CUDA AWQ GE… |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-26T103002+0900-6bd65fe2/README.md)**

- **model/parsers: treat closed undeclared GLM tool calls as literal content：** 未確認 — テスト実行環境のOS・Goバージョン・ハードウェア詳細／テスト結果の件数・成否ログ／第三者による再現報告の有無／マージ予定・収録リリース番号
- **\[Bugfix\] Use int64 index arithmetic in qkv_padded_fp8_quant Triton kernel：** 未確認 — int64化によるカーネル実行速度への影響／RTX 5880 Ada以外のGPUアーキテクチャでの動作／第三者による再現報告の有無／マージ予定・収録リリース番号
- **\[Docs\] Explain the Flat Model interface in vLLM：** 未確認 — マージ予定・ドキュメント公開URL／関連PR（#42770, #44144, #52737）の最新ステータス
- **\[Bugfix\]\[Quantization\] Handle partial tiles in CUDA AWQ dequantization：** 未確認 — フルビルド・全体テストスイートの結果／RTX 3050 Laptop (SM86)以外のGPUでの動作／第三者による再現報告の有無／マージ予定・収録リリース番号
- **\[Bugfix\]\[Quantization\] Validate CUDA AWQ GEMM groups along the input dimension：** 未確認 — フルビルド・全体テストスイートの結果／RTX 3050 Laptop (SM86)以外のGPUでの動作／第三者による再現報告の有無／マージ予定・収録リリース番号

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
