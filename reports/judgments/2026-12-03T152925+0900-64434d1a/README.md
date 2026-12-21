# 検証レポート

**更新：2026-12-03 15:34:25 JST**

[最新の検証](../../README.md)

## 🆕 NEW · b12949: jinja: use bitmask for input marking (#33553)

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] b12949はJinjaの入力マーキングをbitmask化する変更を収録する（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12949)、取得日2026-12-03）。

**判定理由：** \[推論\] テキストとメディアの入力区別を拡張する基盤として検討価値があるが、サーバー側の完成機能として扱わない（根拠：[出典](https://github.com/ggml-org/llama.cpp/pull/33553)、取得日2026-12-03）。

**評価環境：** \[事実\] 対象はJinja入力処理で、特定ハードウェアの性能報告ではない（[出典](https://github.com/ggml-org/llama.cpp/pull/33553)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] PR #33553はマージ済みで、入力がplain textかmediaかをマーキングする変更と説明される（[出典](https://github.com/ggml-org/llama.cpp/pull/33553)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] メディアマーカーを含むchat completion requestのエラー回避には、サーバーへの接続を行う後続PRが説明されている（[出典](https://github.com/ggml-org/llama.cpp/pull/33553)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：性能値、独立再現、利用者実測、後続PRの収録状況、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。

### E. 次の確認

\[推論\] 後続のサーバー実装を確認し、同一テンプレートでテキスト・メディア混在リクエストの挙動を比較する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b12949](https://github.com/ggml-org/llama.cpp/releases/tag/b12949) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 再取得でb12949と対象変更の収録を照合。
- [https://github.com/ggml-org/llama.cpp/pull/33553](https://github.com/ggml-org/llama.cpp/pull/33553) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] マージ状態、入力マーキングの目的、後続サーバー実装の説明を照合。

## 🆕 NEW · b12940

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] b12940はMetal・Vulkanの演算変更を含むcommit 89a6a47を指す（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12940)、取得日2026-12-03）。

**判定理由：** \[推論\] GPUバックエンドの数値計算修正として検討価値があるが、速度改善とは断定できない（根拠：[出典](https://github.com/ggml-org/llama.cpp/commit/89a6a47)、取得日2026-12-03）。

**評価環境：** \[事実\] 対象はMetalのELU・EXPM1・XIELUとVulkanのELUである（[出典](https://github.com/ggml-org/llama.cpp/commit/89a6a47)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] commitはMetalのELUへのTaylor series適用とVulkan ELUの修正を説明し、PR #33226に対応する（[出典](https://github.com/ggml-org/llama.cpp/commit/89a6a47)、取得日2026-12-03）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] 未確認：具体的な評価GPU、モデル品質への影響、性能値、独立再現、利用者実測、PRのマージ日時、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。
- \[事実\] 再取得で撤回を要する記述は該当なし。

### E. 次の確認

\[推論\] Metal・Vulkanそれぞれで同一入力の演算誤差と推論出力を旧版と比較し、速度は別途測定する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b12940](https://github.com/ggml-org/llama.cpp/releases/tag/b12940) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] リリースとcommit 89a6a47の対応を再照合。
- [https://github.com/ggml-org/llama.cpp/commit/89a6a47](https://github.com/ggml-org/llama.cpp/commit/89a6a47) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] Metal・Vulkanの対象演算と変更説明を再照合。

## 🆕 NEW · b12939

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] b12939のリリース本文はmistral-large4のRoPEテストがランダムに失敗する問題の修正を示す（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12939)、取得日2026-12-03）。

**判定理由：** \[推論\] テストの安定性改善として確認する価値があり、推論性能の改善には読み替えない（根拠：[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12939)、取得日2026-12-03）。

**評価環境：** \[事実\] 対象はmistral-large4のRoPEテストである（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12939)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] b12939はcommit 0df4073を指し、変更をPR #33519として記載する（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12939)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 修正対象としてテストのランダム失敗が報告されるが、実運用の推論不具合を意味するかは未確認（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12939)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：詳細な失敗条件、対象ハードウェア、PRのマージ詳細、性能値、独立再現、利用者実測、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（テスト変更）。

### E. 次の確認

\[推論\] 修正差分と乱数・許容誤差の設定を確認し、該当RoPEテストの反復実行で安定性を確かめる。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b12939](https://github.com/ggml-org/llama.cpp/releases/tag/b12939) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] リリース、commit、RoPEテスト修正の記載を再照合。

## 🆕 NEW · b12938

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] b12938はAmazon-FMR/Ergo対応を収録する（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12938)、取得日2026-12-03）。

**判定理由：** \[推論\] マージ済みのモデル対応と投稿者の実行報告があり、動作・品質・メモリの追加測定に価値がある（根拠：[出典](https://github.com/ggml-org/llama.cpp/pull/33485)、取得日2026-12-03）。

**評価環境：** \[事実\] 投稿者の条件はrtx-pro-6000x8、全層GPU配置、カード間layer split、未調整である（[出典](https://github.com/ggml-org/llama.cpp/pull/33485)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] PR #33485はマージ済みで、投稿者はwikitext-2 test、ctx 2048、40 chunksでperplexityを「2.03 ± 0.014」と報告する（[出典](https://github.com/ggml-org/llama.cpp/pull/33485)、取得日2026-12-03）。
- \[事実\] 投稿者はモデルを「1.1T」と記載し、重み参照先[出典](https://huggingface.co/Amazon-FMR/Ergo)とGGUF参照先[出典](https://huggingface.co/ggml-org/Ergo-GGUF)を提示するが、両HFリポジトリの原文・ファイルは未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/33485)、取得日2026-12-03）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] 未確認：重みファイルの公開実態、LICENSE名・原文・商用利用可否、活性パラメータ数、量子化ファイル一覧、他ランタイム対応、独立再現、利用者実測。
- \[事実\] 投稿者によるPyTorchとの部分モデルlogits照合は、独立した性能再現には数えない。

### E. 次の確認

\[推論\] HF重みとLICENSE原文を確認し、同一量子化・コンテキスト・GPU配置で品質、prefill/decode、メモリを測定する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b12938](https://github.com/ggml-org/llama.cpp/releases/tag/b12938) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] Ergo対応のリリース収録を再照合。
- [https://github.com/ggml-org/llama.cpp/pull/33485](https://github.com/ggml-org/llama.cpp/pull/33485) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] マージ状態、投稿者の実行条件、perplexityとHF参照先を再照合。

## 🆕 NEW · TreeFlash Support

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] TreeFlashによる木構造の投機デコードと検証を追加するDraft PRである（[出典](https://github.com/ggml-org/llama.cpp/pull/33583)、取得日2026-12-03）。

**判定理由：** \[推論\] デコード高速化につながる新機能として追跡価値があるが、完成・リリース済みの機能としては扱えない（根拠：[出典](https://github.com/ggml-org/llama.cpp/pull/33583)、取得日2026-12-03）。

**評価環境：** \[事実\] 投稿者の記載範囲はCPU・CUDA実装、互換Nemotron-H hybrid target、単一server slotである（[出典](https://github.com/ggml-org/llama.cpp/pull/33583)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はNemotron 3.6 Bolt向けに、同一draft backboneと専用scoring headで代替継続を提案し、target pass当たりの受理増加を目指すと説明する（[出典](https://github.com/ggml-org/llama.cpp/pull/33583)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] Draftかつ未マージで、現時点の対象範囲に単一slotの制限が記載される（[出典](https://github.com/ggml-org/llama.cpp/pull/33583)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、定量的速度・メモリ・品質、独立再現、利用者実測、対応重みの公開実態。
- \[事実\] ランタイム候補としてモデル固有項目は該当なし、関連モデルのLICENSE・商用利用可否・パラメータ数・量子化版は未確認。

### E. 次の確認

\[推論\] マージと対応重み公開を追跡し、同一target・draft・sampling設定で受理率とdecode速度を測定する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/33583](https://github.com/ggml-org/llama.cpp/pull/33583) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] Draft状態、CPU/CUDA、単一slot、方式と目的を再照合。

## 🆕 NEW · openvino: CI fixes, add Q2_0 support, improve NPU support

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] OpenVINOのELUテスト修正、Q2_0重み対応、GPUモデル対応、NPU対応改善を提案する未マージPRである（[出典](https://github.com/ggml-org/llama.cpp/pull/33579)、取得日2026-12-03）。

**判定理由：** \[推論\] 対応量子化とアクセラレータ動作の拡大、長文品質の修正を含み、具体的な動作確認が必要である（根拠：[出典](https://github.com/ggml-org/llama.cpp/pull/33579)、取得日2026-12-03）。

**評価環境：** \[事実\] 対象はOpenVINO GPU・NPUで、NPU static graphではRoPE cos/sinをhost上のf32で計算する（[出典](https://github.com/ggml-org/llama.cpp/pull/33579)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はQ2_0をternary weights対応と説明し、large embedding tablesのhost gatherを既定化、host側RoPE計算でNPUのlong-context accuracyを修正すると主張する（[出典](https://github.com/ggml-org/llama.cpp/pull/33579)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 修正対象としてELU op testとNPU長文精度の問題が記載される（[出典](https://github.com/ggml-org/llama.cpp/pull/33579)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、GPU・NPU機種、性能・品質の定量値、独立再現、利用者実測、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版公開は該当なし（ランタイム候補）。

### E. 次の確認

\[推論\] GPUとNPUを分け、同一モデル・コンテキストで旧版との長文精度、速度、hostメモリを比較する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/33579](https://github.com/ggml-org/llama.cpp/pull/33579) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] Open状態、OpenVINO変更、Q2_0、NPU精度修正の説明を再照合。

## 🆕 NEW · \[MM\] Support encoder CUDA graph for DiffusionGemma

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] DiffusionGemmaのvision encoderへCUDA graphを追加するDraft PRである（[出典](https://github.com/vllm-project/vllm/pull/71484)、取得日2026-12-03）。

**判定理由：** \[推論\] 投稿者の画像処理時間短縮報告があり、画像条件を固定した追試に価値がある（根拠：[出典](https://github.com/vllm-project/vllm/pull/71484)、取得日2026-12-03）。

**評価環境：** \[事実\] 投稿者の条件は「87d2ad0e7e with this change, 1x H200」である（[出典](https://github.com/vllm-project/vllm/pull/71484)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は画像についてgraph出力がeagerとbit-identicalで、画像当たり「about 32 ms vs 37 ms」と報告する（[出典](https://github.com/vllm-project/vllm/pull/71484)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 動画対応はPR #69016に依存し、そのマージまでDraftと説明される（[出典](https://github.com/vllm-project/vllm/pull/71484)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、画像サイズ・batch条件の全詳細、end-to-end速度、独立再現、利用者実測、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。

### E. 次の確認

\[推論\] 画像サイズとbatchを固定してeager/graphを比較し、動画は依存修正の状態を確認して別評価する。

### 出典

- [https://github.com/vllm-project/vllm/pull/71484](https://github.com/vllm-project/vllm/pull/71484) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] Draft、H200条件、画像時間と動画依存を再照合。

## 🆕 NEW · \[Model\] Add native StartLux decisions with images, video, and wide choices

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] StartLuxの画像・動画・多数選択肢を含むnative decisions対応を追加する未マージPRである（[出典](https://github.com/vllm-project/vllm/pull/71479)、取得日2026-12-03）。

**判定理由：** \[推論\] マルチモーダルな意思決定APIの新機能として検討価値があり、参照実装との出力一致を実測すべきである（根拠：[出典](https://github.com/vllm-project/vllm/pull/71479)、取得日2026-12-03）。

**評価環境：** \[事実\] 投稿者はNVIDIA B300、StartLux-Decision-v1.1-0.8B-Instant、checkpoint「6496ae64」で検証したと報告する（[出典](https://github.com/vllm-project/vllm/pull/71479)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は/v1/decisionsと/v1/systemoneで、100 text choices、27 image choices、27 video choicesを確認し、text/imageの独立したgroup/final readとの最大確率差を「5.64e-11」と報告する（[出典](https://github.com/vllm-project/vllm/pull/71479)、取得日2026-12-03）。
- \[事実\] この比較は投稿者自身の参照手順との比較であり、第三者による独立再現ではない（[出典](https://github.com/vllm-project/vllm/pull/71479)、取得日2026-12-03）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、実運用の品質・速度・メモリ、第三者再現、利用者実測、LICENSE原文と商用利用条件。
- \[事実\] ランタイム候補のモデル固有項目は該当なし、関連checkpointの重み公開・実パラメータ数・量子化版は未確認。

### E. 次の確認

\[推論\] 同一checkpointと候補集合で参照実装との確率一致、画像・動画処理、予算超過時の動作を検証する。

### 出典

- [https://github.com/vllm-project/vllm/pull/71479](https://github.com/vllm-project/vllm/pull/71479) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 未マージ状態、API追加、B300での投稿者検証を再照合。

## 🆕 NEW · \[MoE\] Fuse tanh-GELU/SiLU activation with per-token FP8 quantize in the FP8 experts (1.03x)

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] FP8 expertsで活性化とper-token FP8量子化を融合する未マージPRである（[出典](https://github.com/vllm-project/vllm/pull/71472)、取得日2026-12-03）。

**判定理由：** \[推論\] 条件付きの速度改善報告があり、同一GPU・attention backendで速度と品質を追試する価値がある（根拠：[出典](https://github.com/vllm-project/vllm/pull/71472)、取得日2026-12-03）。

**評価環境：** \[事実\] 投稿者はDiffusionGemma-26B-A4B-it-FP8-dynamic、one H200、TP=1、512 SPEED-Bench 2k low-entropy prompts、thinking on、max_tokens 2000、canvas 256、24 denoising stepsでmainと比較した（[出典](https://github.com/vllm-project/vllm/pull/71472)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者のdenoising steps/sの改善主張はFLASH_ATTN（FA4）で「1.01–1.02x」、TRITON_ATTNで「1.02–1.03x」であり、tok/sではない（[出典](https://github.com/vllm-project/vllm/pull/71472)、取得日2026-12-03）。
- \[事実\] 投稿者のGPQA Diamond avg@16はmain「69.26 ± 0.65」、PR「68.31 ± 0.50」で、paired differenceの95% CIは「\[−2.39, +0.50\]」と記載される（[出典](https://github.com/vllm-project/vllm/pull/71472)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] SM89は二段階丸めを理由に別カーネル経路を維持し、融合にはactivation等の条件がある（[出典](https://github.com/vllm-project/vllm/pull/71472)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、独立した性能再現、利用者実測、他GPUでの効果、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版公開は該当なし（ランタイム候補）。

### E. 次の確認

\[推論\] 同一commit基準・attention backend・concurrencyで比較し、denoising steps/sと品質差を別々に評価する。

### 出典

- [https://github.com/vllm-project/vllm/pull/71472](https://github.com/vllm-project/vllm/pull/71472) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 未マージ状態、融合条件、H200測定設定、速度とGPQA値を再照合。

## 🆕 NEW · \[RL\]\[Model Loader\] Direct reload of online quantization by default

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] 対応するonline quantization構成をautoモードでdirect reloadへ振り分ける未マージPRである（[出典](https://github.com/vllm-project/vllm/pull/71471)、取得日2026-12-03）。

**判定理由：** \[推論\] RL用途の重み更新経路を変更するため、更新後の正しさと構成別の動作を確認する価値がある（根拠：[出典](https://github.com/vllm-project/vllm/pull/71471)、取得日2026-12-03）。

**評価環境：** \[事実\] 対象はVLLM_RELOAD_MODE=autoと--weight-transfer-configを使う対応online quantization構成で、EPLB等の除外条件がある（[出典](https://github.com/vllm-project/vllm/pull/71471)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は構成からモデル単位でquantize-on-loadの可否を決め、非対応構成は従来経路を保つと説明する（[出典](https://github.com/vllm-project/vllm/pull/71471)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 投稿者はcheckpoint-methodとonline-methodが混在するモデルで、layerwise reloadがmeta tensor上の処理により最初の更新でクラッシュする問題を説明する（[出典](https://github.com/vllm-project/vllm/pull/71471)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、測定ハードウェア、更新時間・メモリの数値、独立再現、利用者実測、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。

### E. 次の確認

\[推論\] 対応・非対応構成を分け、初回と反復reload後のlogits、更新時間、メモリを同一環境で確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/71471](https://github.com/vllm-project/vllm/pull/71471) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 未マージ状態、autoの変更、構成条件と既存クラッシュ説明を再照合。

## 🆕 NEW · \[Bugfix\]\[Model\] GLM-5-Next: implement compute_logits_local for batch-sharded sampling

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] GLM-5-Nextの両entry pointにcompute_logits_localを追加する未マージPRである（[出典](https://github.com/vllm-project/vllm/pull/71468)、取得日2026-12-03）。

**判定理由：** \[推論\] batch-sharded samplingを有効にする修正として動作確認が必要であり、修正自体の高速化とは断定しない（根拠：[出典](https://github.com/vllm-project/vllm/pull/71468)、取得日2026-12-03）。

**評価環境：** \[事実\] 対象はGLM-5-NextのGPU sampling経路と--enable-batch-sharded-samplingである（[出典](https://github.com/vllm-project/vllm/pull/71468)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はrank-local logitsを返すメソッドを追加し、テキストモデルとmultimodal wrapperの機能ゲートを通すと説明する（[出典](https://github.com/vllm-project/vllm/pull/71468)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 投稿者によれば、既存実装ではフラグを受理しても必要なメソッドがなく、samplingがreplicatedのままになる（[出典](https://github.com/vllm-project/vllm/pull/71468)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、実測GPU・TP条件、速度効果、独立再現、利用者実測、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。

### E. 次の確認

\[推論\] 同一モデル・TP構成で機能有効化ログとlocal logitsの再結合一致を確認し、sampling性能を別途測定する。

### 出典

- [https://github.com/vllm-project/vllm/pull/71468](https://github.com/vllm-project/vllm/pull/71468) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 未マージ状態、機能が無効になる原因と追加メソッドを再照合。

## 🆕 NEW · \[Bugfix\]\[Kernel\] Prevent int32 overflow in per_token_group_quant_8bit_kernel

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] per-token group量子化カーネルのindex計算を拡幅し、整数overflowを防ぐ未マージPRである（[出典](https://github.com/vllm-project/vllm/pull/71463)、取得日2026-12-03）。

**判定理由：** \[推論\] 大きな量子化入力の正しさと安定性に関わるため、境界条件の再現確認に価値がある（根拠：[出典](https://github.com/vllm-project/vllm/pull/71463)、取得日2026-12-03）。

**評価環境：** \[事実\] 対象はcsrc/quantization/w8a8/fp8/per_token_group_quant.cuのCUDA実装である（[出典](https://github.com/vllm-project/vllm/pull/71463)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は乗算前のint64_t化と関連indexの拡幅を提案する（[出典](https://github.com/vllm-project/vllm/pull/71463)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 投稿者はcolumn-major scale bufferの大きなindex計算がoverflowし、負のoffsetとillegal memory accessを生じ得ると報告する（[出典](https://github.com/vllm-project/vllm/pull/71463)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、実機再現条件、影響モデル、速度への影響、独立再現、利用者実測、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（カーネル変更）。

### E. 次の確認

\[推論\] index境界付近の入力形状を固定し、旧版と修正版の出力一致・メモリアクセスエラーを比較する。

### 出典

- [https://github.com/vllm-project/vllm/pull/71463](https://github.com/vllm-project/vllm/pull/71463) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 未マージ状態、overflow箇所と修正内容を再照合。

## 🆕 NEW · app/ui: do not send model search queries upstream when cloud is disabled

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] cloud無効時のModelPickerによるupstream問い合わせを抑制する未マージPRである（[出典](https://github.com/ollama/ollama/pull/20115)、取得日2026-12-03）。

**判定理由：** \[推論\] ローカル推論UIの外部通信制御として重要で、通信を観測する動作確認が必要である（根拠：[出典](https://github.com/ollama/ollama/pull/20115)、取得日2026-12-03）。

**評価環境：** \[事実\] 対象はdesktop ModelPicker、OLLAMA_NO_CLOUD=1、およびcloud状態の読込前であり、推論バックエンド固有の変更ではない（[出典](https://github.com/ollama/ollama/pull/20115)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はcloud状態が判明するまで両問い合わせ経路をfail closedにし、無効時のregistry suggestionとstaleness badgeを抑止すると説明する（[出典](https://github.com/ollama/ollama/pull/20115)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 投稿者はcloud無効時にもraw search textと選択したlocal model nameが/api/v1/model/upstreamへ送られていたと報告する（[出典](https://github.com/ollama/ollama/pull/20115)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、独立した通信挙動の再現、利用者実測、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版、性能ベンチマークは該当なし（UI通信制御）。

### E. 次の確認

\[推論\] cloud状態の読込前・無効・有効を分け、検索とモデル選択時のHTTP通信を確認する。

### 出典

- [https://github.com/ollama/ollama/pull/20115](https://github.com/ollama/ollama/pull/20115) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 未マージ状態、外部送信の報告、抑止条件を再照合。

## 🆕 NEW · server: keep models with unreadable configs in the list

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] configが読めないローカルモデルも一覧に残す未マージPRである（[出典](https://github.com/ollama/ollama/pull/20113)、取得日2026-12-03）。

**判定理由：** \[推論\] 壊れたモデルの発見・削除を可能にする運用上の修正として、異常config条件での確認に価値がある（根拠：[出典](https://github.com/ollama/ollama/pull/20113)、取得日2026-12-03）。

**評価環境：** \[事実\] 対象はmanifestが読める一方、config blobが欠落・不正な状態でのserverとollama listである（[出典](https://github.com/ollama/ollama/pull/20113)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はmanifest由来のname・digest・declared size・modification timeを保持し、取得できないconfig情報を空欄にすると説明する（[出典](https://github.com/ollama/ollama/pull/20113)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 投稿者は正常モデルの一覧とHTTP 200が返る一方、破損tagが隠れてollama rmの対象を発見できない問題を報告する（[出典](https://github.com/ollama/ollama/pull/20113)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：収録リリース、独立再現、利用者実測、LICENSE原文と商用利用条件。
- \[事実\] モデル固有の重み・パラメータ数・量子化版、性能ベンチマークは該当なし（モデル一覧処理）。

### E. 次の確認

\[推論\] 一時的な検証データでconfig欠落・不正を再現し、一覧表示、正常モデルへの影響、削除可能性を確認する。

### 出典

- [https://github.com/ollama/ollama/pull/20113](https://github.com/ollama/ollama/pull/20113) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 未マージ状態、config異常時の問題とfallback仕様を再照合。

## 🆕 NEW · Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] Qwen3-4Bを基盤に、人材マッチングの複数タスクをSFTとGSPOで後学習する論文である（[出典](https://arxiv.org/abs/2612.04106v1)、取得日2026-12-03）。

**判定理由：** \[推論\] 小型モデルの業務品質とGPU servingを併せた報告として検討価値があるが、用途固有の結果を汎用品質に一般化しない（根拠：[出典](https://arxiv.org/html/2612.04106v1)、取得日2026-12-03）。

**評価環境：** \[事実\] 著者のserving評価はQwen3-4BへのLoRA、vLLM、single NVIDIA L40、no-CoT、各タスク1,000 requests、最大concurrency 8の飽和負荷である（[出典](https://arxiv.org/html/2612.04106v1)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 著者は構造化タスクのexact-matchがSFTで「72.4/59.8」、RL4で「88.4/64.1」と報告する（[出典](https://arxiv.org/abs/2612.04106v1)、取得日2026-12-03）。
- \[事実\] 著者のsingle-GPU QPSはoverall matching「5.55」、dimension extraction「7.34」、dimension-level matching「1.43」で、end-to-end latencyには前後処理を含む（[出典](https://arxiv.org/html/2612.04106v1)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 著者はオンライン導入で職種による正負の効果が相殺され、全体一律の再ランキング介入を支持しないと報告する（[出典](https://arxiv.org/abs/2612.04106v1)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：後学習重み・LoRAの公開URL、LICENSE名と原文に基づく商用利用可否、正確な総数・活性パラメータ数、量子化版、ランタイムの対応リリース。
- \[事実\] 独立再現と利用者実測は未確認であり、著者の測定を第三者再現に数えない。

### E. 次の確認

\[推論\] adapterと評価データの公開条件を確認し、同一タスク・no-CoT・負荷設定で品質とserving性能を比較する。

### 出典

- [https://arxiv.org/abs/2612.04106v1](https://arxiv.org/abs/2612.04106v1) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 論文公開、基盤モデル、exact-matchとオンライン結果を再照合。
- [https://arxiv.org/html/2612.04106v1](https://arxiv.org/html/2612.04106v1) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] serving構成、負荷条件、Table 11のQPSを再照合。

## 🆕 NEW · Counter with peace! Persona-guided Discrete Stochastic Processes for Conditioned Counterspeech Generation

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] persona条件付きcounterspeech向けの離散拡散方式PULSEとPeaceCONANを提案する論文である（[出典](https://arxiv.org/abs/2612.03629v1)、取得日2026-12-03）。

**判定理由：** \[推論\] persona制御という品質・機能面の研究候補として検討価値があるが、推論効率の改善は確認できない（根拠：[出典](https://arxiv.org/html/2612.03629v1)、取得日2026-12-03）。

**評価環境：** \[事実\] 論文は4-bit quantization、LoRA r=16・alpha=32、NVIDIA A100の80 GBでの学習、72%/8%/20% splitとseed 42を記載する（[出典](https://arxiv.org/html/2612.03629v1)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 著者は36 baselinesに対し、ROUGE-1とBERTScoreで「approximately 3 points」、ROUGE-2とcosine similarityで「approximately 2 points」の改善を主張する（[出典](https://arxiv.org/abs/2612.03629v1)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 著者は評価設定が推論latency向けには最適化されていないと明記し、persona指標が包括的な修辞品質を意味しないことも説明する（[出典](https://arxiv.org/html/2612.03629v1)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：重み公開URL、モデルLICENSE名・原文・商用利用可否、総数・活性パラメータ数、配布量子化版、主要ランタイム対応とリリース。
- \[事実\] 未確認：独立再現、利用者実測、推論速度・メモリ。
- \[事実\] 論文中の4-bit実験設定は、量子化重みの公開を確認する根拠にはならない。

### E. 次の確認

\[推論\] 重み・データ・評価コードと利用条件を確認し、persona品質と推論コストを別々に評価する。

### 出典

- [https://arxiv.org/abs/2612.03629v1](https://arxiv.org/abs/2612.03629v1) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 論文公開、PULSE、著者の品質改善主張を再照合。
- [https://arxiv.org/html/2612.03629v1](https://arxiv.org/html/2612.03629v1) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 学習・量子化条件と評価上の留保を再照合。

## 🆕 NEW · Benchmarking Small Language Models for Legal Retrieval-Augmented Generation: Structural Validity, Citation Compliance, and Inference Efficiency

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] llama.cppを使うローカル法律RAGで、小型モデルの構造遵守・引用・推論効率を比較する論文である（[出典](https://arxiv.org/abs/2612.01130v2)、取得日2026-12-03）。

**判定理由：** \[推論\] 品質と速度を別評価する比較設計に価値があるが、単一環境の結果を他のハードウェアへ直接転用できない（根拠：[出典](https://arxiv.org/html/2612.01130v2)、取得日2026-12-03）。

**評価環境：** \[事実\] 著者の環境はi7-1360P、GPU「Not Used」、RAM「15.69 GB detected (16 GB approx.)」、Windows 10 Home、llama-cpp-python「0.3.36」で、context 4,096、最大160 new tokens、temperature 0.1、top-p 0.9を用いる（[出典](https://arxiv.org/html/2612.01130v2)、取得日2026-12-03）。

### B. 性能報告と再現状況

- \[事実\] 著者はLlama-3.2-1Bのmean end-to-end throughputを「6.21 tokens/s」、Phi-3 Mini Q4のcitation-grounded response rateを「0.38」、mean TTFTを「69.11 s」と報告する（[出典](https://arxiv.org/abs/2612.01130v2)、取得日2026-12-03）。
- \[事実\] これは論文著者による比較実験であり、この論文の結果を独立に追試した再現ソースは未確認（[出典](https://arxiv.org/html/2612.01130v2)、取得日2026-12-03）。

### C. 負の情報

- \[事実\] 引用指標は法的正確性を検証せず、全50 queriesを用いた結果は公式40-query test splitの結果ではないと明記される（[出典](https://arxiv.org/html/2612.01130v2)、取得日2026-12-03）。

### D. 未確認事項

- \[事実\] 未確認：評価重みの正確な公開URL・revision、各LICENSE原文と商用利用可否、全モデルの正確なパラメータ数・量子化仕様、ランタイム対応のIssue・リリース。
- \[事実\] 未確認：論文結果の独立再現、利用者実測、異なる出力予算での感度。
- \[事実\] 新規モデルの重み公開は該当なし（既存モデルの比較論文）。

### E. 次の確認

\[推論\] 重みrevision・量子化・検索結果・promptを固定し、構造遵守、引用、TTFT、end-to-end throughputを分けて比較する。

### 出典

- [https://arxiv.org/abs/2612.01130v2](https://arxiv.org/abs/2612.01130v2) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] 論文と版、著者の性能・引用指標を再照合。
- [https://arxiv.org/html/2612.01130v2](https://arxiv.org/html/2612.01130v2) · 確認 2026-12-03T06:30:30+00:00 — \[事実\] ハードウェア、生成条件、評価限界を再照合。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
