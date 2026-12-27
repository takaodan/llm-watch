# 検証レポート

**更新：2026-12-27 10:31:11 JST**

[最新の検証](../../README.md)

## New · \[Rust Frontend\]\[Multimodal\] Support image and video inputs for Muse Glimmer

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://github.com/vllm-project/vllm/pull/78132), 2026-12-27) vLLMのRustフロントエンド（vllm-chat）に、Muse Glimmer（model_type: "muse_glimmer"、1.0および1.5系）の画像・動画入力を扱うMuseGlimmerSpecとMuseGlimmerVisionProcessorを追加するオープンPR（未マージ、1 commit、+1879/-2、6 files）。vision_configがないテキスト専用チェックポイントはテキスト専用として扱う。既存のPillow互換LANCZOSリサンプラの可視性を広げて再利用し、test_render_multimodal.pyにmeta-models/Muse-Glimmer-1.5-30B-NVFP4を追加している。

**判定理由：** \[事実\]([出典](https://github.com/vllm-project/vllm/pull/78132), 2026-12-27) RustフロントエンドでMuse Glimmerのマルチモーダル起動が失敗する問題（#78125）の解消PRだが、現時点ではopen・未マージである。\[推論\] マルチモーダル利用価値はあるため、マージ状況とBuildkiteのRust/Pythonパリティテスト結果を確認する価値がある。

**評価環境：** \[事実\]([出典](https://github.com/vllm-project/vllm/pull/78132), 2026-12-27) 投稿者ローカル検証: macOS Apple Silicon、cargo 1.95.0、commit a76c27b868beb17699e9edc48d859b23288ffe11。cargo test -p vllm-chat --lib で699 passed; 0 failed; 0 ignored（新規13テスト含む、6.98s）。clippy（-D warnings）、cargo fmt --check、ruff check/format --check が通過。

### B. 性能報告と再現状況

- \[投稿者の主張\]\[事実\]([出典](https://github.com/vllm-project/vllm/pull/78132), 2026-12-27) commit a76c27b868beb17699e9edc48d859b23288ffe11 上で cargo test -p vllm-chat --lib の699テストが6.98秒で通過し、Muse Glimmer 1.0/1.5（Muse-Glimmer-1.5-30B-NVFP4、Muse-Glimmer-1.5-30B、Muse-Glimmer-30B）でimage_urlおよびvideo_urlが有効になる。
- \[第三者による再現\] 未調査（本PRのコメント・レビュー上の再現報告は未確認）。

### C. 不具合・制約・注意点

- \[事実\]([出典](https://github.com/vllm-project/vllm/pull/78132), 2026-12-27) 未マージ（state: open）。
- \[事実\]([出典](https://github.com/vllm-project/vllm/pull/78132), 2026-12-27) 投稿者のローカルmacOS環境にはtorchvisionがないため、test_render_multimodal.pyは直接実行されていない。

### D. 未確認事項

- Buildkite CI（tests/entrypoints/e2e/frontend_parity）の実行結果およびマージ見込みは未確認。
- モデル自体のライセンス原文・重み公開状況・ベンチマークはPR対象外（ランタイムPRのため該当なし／未確認）。

### E. 次に確認すること

BuildkiteのRust/Pythonパリティテスト通過とPRマージを確認し、必要であればLinux GPU環境でvllm launch renderを用いたimage_url/video_urlの動作確認を行う。

### 出典

- [https://github.com/vllm-project/vllm/pull/78132](https://github.com/vllm-project/vllm/pull/78132) · 確認 2026-12-27T10:30:14+09:00 — open・未マージのPR。Rustフロントエンドでmuse_glimmerの画像・動画入力対応を追加。macOS Apple Silicon上で699ユニットテスト通過と記載、torchvision不足でE2Eパリティテストは未実行。

## New · \[Bugfix\]\[MoE\]\[LoRA\] Stash unquantized hidden states during Triton MoE warmup

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://github.com/vllm-project/vllm/pull/78129), 2026-12-27) FP8 MoEモデルを--enable-lora付きで起動した際、Triton MoEウォームアップ（vllm/model_executor/warmup/triton_moe_warmup.py）がFP8量子化済みhidden_statesをそのまま渡し、_fused_moe_lora_one_shot_kernelでAssertionError: Unsupported lhs dtype fp8e4nvが発生する不具合（#78126）の修正PR（open・未マージ、1 commit、+176/-29、2 files）。通常推論経路と同様に未量子化のhidden_statesをlora_ctx.original_hidden_statesに退避し、例外時も含めて終了後にクリアする。

**判定理由：** \[事実\]([出典](https://github.com/vllm-project/vllm/pull/78129), 2026-12-27) 投稿者環境にはGPUがなく、CPUユニットテストのみで検証されている。\[推論\] FP8 MoE + LoRAの起動クラッシュを解消する実用的な不具合修正だが、GPUでのE2E起動確認が不可欠なため「要実測」とする。

**評価環境：** \[事実\]([出典](https://github.com/vllm-project/vllm/pull/78129), 2026-12-27) 投稿者ローカル検証: CPUユニットテスト（commit 10b5f6aeeabc21d24e16ef847b2adfa890b24a83）。pytest tests/model_executor/test_triton_moe_warmup.py で4 passed in 4.56s。ruff check/format --check通過。

### B. 性能報告と再現状況

- \[投稿者の主張\]\[事実\]([出典](https://github.com/vllm-project/vllm/pull/78129), 2026-12-27) CPUユニットテスト4件が4.56秒で通過し、未量子化bfloat16活性化の退避、FP8入力の受け渡し、例外発生時のoriginal_hidden_statesクリア、LoRAコンテキスト不在時の動作を確認した。
- \[第三者による再現\] 未調査（GPU上での再現報告は未確認）。

### C. 不具合・制約・注意点

- \[事実\]([出典](https://github.com/vllm-project/vllm/pull/78129), 2026-12-27) 未マージ（state: open）。
- \[事実\]([出典](https://github.com/vllm-project/vllm/pull/78129), 2026-12-27) 投稿者環境にGPUがないため、--quantization fp8 --enable-loraによるGPU E2E起動確認は未実施。

### D. 未確認事項

- GPU環境（Triton MoE経路）でのE2E起動およびOOM時のバッファ解放挙動は未確認。
- CI結果およびコメント3件の詳細は未確認。

### E. 次に確認すること

PRマージ後にTriton MoEカーネルを使用するGPU環境でFP8 MoEモデルを--quantization fp8 --enable-lora付きで起動し、ウォームアップがクラッシュせず完了することを確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/78129](https://github.com/vllm-project/vllm/pull/78129) · 確認 2026-12-27T10:30:14+09:00 — open・未マージのPR。Triton MoEウォームアップ時に未量子化hidden_statesをlora_ctx.original_hidden_statesへ退避する修正。CPUユニットテスト4件通過、GPU E2E確認は未実施。

## New · b13723

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13723), 2026-12-27) llama.cppプレリリースb13723（2026-12-26T18:47:06Z公開、target_commitish: a08d6ab729313aececdd998b2c803edce9600b87）。VulkanバックエンドのGATED_DELTA_NETシェーダーで、トークンごとの2回のsubgroup reductionをvec3の1回に統合する変更（#35618）を含む。NVIDIAコンパイラの性能問題も回避すると記載。

**判定理由：** \[事実\]([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13723), 2026-12-27) RTX 5090およびRTX 4070でKDA prefillとdecodeの演算時間短縮およびKimi-Linear-48B-A3Bのpp512改善が報告されている。\[推論\] 性能報告がリリースノート内の投稿者測定のみで第三者による再現がないため、対象Vulkan環境での比較測定が望ましい。

**評価環境：** \[事実\]([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13723), 2026-12-27) Vulkanバックエンド。リリースノート記載の測定環境はRTX 5090およびRTX 4070（KDA prefill op time、Kimi-Linear-48B-A3B IQ1_M、Qwen3.6-35B-A3B decode）。

### B. 性能報告と再現状況

- \[投稿者の主張\]\[事実\]([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13723), 2026-12-27) KDA prefill op time（before -&gt; after）: RTX 5090, 16 heads, 256 tokensで150 -&gt; 90 us、RTX 5090, 4 heads, 1024 tokensで591 -&gt; 348 us、RTX 4070, 16 heads, 256 tokensで183 -&gt; 167 us、RTX 4070, 4 heads, 1024 tokensで581 -&gt; 450 us。
- \[投稿者の主張\]\[事実\]([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13723), 2026-12-27) Kimi-Linear-48B-A3B IQ1_M（RTX 5090）: pp512 9607 -&gt; 9994 t/s、tg128はノイズ範囲内。RTX 4070ではいずれも0.4%以内。Qwen3.6-35B-A3B decode（RTX 5090）: GATED_DELTA_NETがトークンあたり111 -&gt; 102 us、tg128はノイズ範囲内。
- \[第三者による再現\] 未調査（リリースノート以外の独立した測定報告は未確認）。

### C. 不具合・制約・注意点

- \[事実\]([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13723), 2026-12-27) coopmatシェーダーは変更されていない（KDA非対応のため）。
- \[事実\]([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13723), 2026-12-27) プレリリース版である。macOS Apple Silicon (arm64, KleidiAI enabled) はDISABLED。

### D. 未確認事項

- AMD/Intel GPUを含む他ベンダーのVulkan環境での効果・回帰の有無は未確認。
- 第三者による性能再現は未確認。

### E. 次に確認すること

Vulkan利用環境でb13723と直前ビルドを比較し、Kimi-LinearやQwen3.6等のGATED_DELTA_NET使用モデルでpp512・tg128と出力の妥当性を測定する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13723](https://github.com/ggml-org/llama.cpp/releases/tag/b13723) · 確認 2026-12-27T10:30:14+09:00 — プレリリースb13723。Vulkan GATED_DELTA_NETのsubgroup reduction統合（#35618）を収録し、RTX 5090/4070でのKDA prefillとdecodeの数値改善を記載。

## New · model/parsers: select earliest block opener in CohereParser

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://github.com/ollama/ollama/pull/20942), 2026-12-27) OllamaのCohereParser（model/parsers/cohere.go）で、同一チャンク内に&lt;&#124;START_ACTION&#124;&gt;の後に&lt;&#124;START_TEXT&#124;&gt;または&lt;&#124;START_RESPONSE&#124;&gt;が現れると、先行するツール呼び出しブロックが破棄される不具合を修正するオープンPR（未マージ、1 commit、+54/-9、2 files）。cohereAwaitingBlockで3種の開始タグのうち最小インデックスのものを選択するよう変更し、回帰テストTestCohereParseActionBeforeTextInSameChunkを追加している。

**判定理由：** \[事実\]([出典](https://github.com/ollama/ollama/pull/20942), 2026-12-27) ツール呼び出し出力のサイレントドロップを防ぐ小規模で明確な修正だが、未マージである。\[推論\] Cohere系モデルのツール呼び出し信頼性に直結するため、マージ動向を確認する価値がある。

**評価環境：** \[事実\]([出典](https://github.com/ollama/ollama/pull/20942), 2026-12-27) 投稿者によるユニットテスト実行（go test -v ./model/parsers -run TestCohere）。OS・ハードウェア・Goバージョンの記載なし。

### B. 性能報告と再現状況

- \[投稿者の主張\]\[事実\]([出典](https://github.com/ollama/ollama/pull/20942), 2026-12-27) go test -v ./model/parsers -run TestCohere が通過した。
- \[第三者による再現\] 未調査（レビュー・再現報告は未確認）。

### C. 不具合・制約・注意点

- \[事実\]([出典](https://github.com/ollama/ollama/pull/20942), 2026-12-27) 未マージ（state: open）。コメント・レビューなし。

### D. 未確認事項

- CIステータスおよび実モデル（Cohere系）でのストリーミング出力検証結果は未確認。
- PRの収録リリースは未確認。

### E. 次に確認すること

PRのレビュー・マージ状況と収録予定のOllamaリリースを確認する。

### 出典

- [https://github.com/ollama/ollama/pull/20942](https://github.com/ollama/ollama/pull/20942) · 確認 2026-12-27T10:30:14+09:00 — open・未マージのPR。CohereParserで最初に出現するブロック開始タグを選ぶよう修正し、go test -v ./model/parsers -run TestCohere通過と記載。

## New · glm-dsa : record layer inputs for DFlash draft models

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://github.com/ggml-org/llama.cpp/pull/35983), 2026-12-27) GLM-5.4（glm-loop）およびグラフを共有するglm-dsaで、DFlashドラフトモデル向けに層入力を記録する変更（open・未マージ、1 commit、+109/-1、2 files）。修正前は--spec-type draft-dflash2が最初のリクエストで"layer input tensor is null"によりアボートする不具合（#35931）を解消する。層入力を要求しない場合、グラフは変化しない。

**判定理由：** \[事実\]([出典](https://github.com/ggml-org/llama.cpp/pull/35983), 2026-12-27) 投稿者はRTX PRO 6000 Blackwell上でGLM-5.4（2.9 bpw GGUF）とRedHatAI/GLM-5.4-DFlash2の実重みテストを実施し、ドラフト受理数を報告している。\[推論\] 投機的デコードの動作不具合を解消する重要な修正だが、glm-dsaはランダム重みのみの検証であり、品質評価や第三者による再現も未実施のため「要実測」とする。

**評価環境：** \[事実\]([出典](https://github.com/ggml-org/llama.cpp/pull/35983), 2026-12-27) CPUおよびCUDAでtest-llama-archsを実行（CPUで全167テスト通過）。実重みテスト: RTX PRO 6000 Blackwell 1基、commit 29bf7a1b2（glm-dsa.cppに同一変更を適用）、GLM-5.4（2.9 bpw GGUF）＋RedHatAI/GLM-5.4-DFlash2、temperature 0、2 draft tokens、短いプロンプト6本。

### B. 性能報告と再現状況

- \[投稿者の主張\]\[事実\]([出典](https://github.com/ggml-org/llama.cpp/pull/35983), 2026-12-27) CPUおよびCUDAでtest-llama-archsの新規チェックが通過し、CPUでは全167テストが通過した。
- \[投稿者の主張\]\[事実\]([出典](https://github.com/ggml-org/llama.cpp/pull/35983), 2026-12-27) RTX PRO 6000 Blackwell上の実重みテスト（2 draft tokens、temperature 0、短いプロンプト6本）で、1209ドラフト中920ドラフトが受理された。
- \[第三者による再現\] 未調査（本PR上のコメント・レビュー・再現報告は未確認）。

### C. 不具合・制約・注意点

- \[事実\]([出典](https://github.com/ggml-org/llama.cpp/pull/35983), 2026-12-27) 未マージ（state: open）。
- \[事実\]([出典](https://github.com/ggml-org/llama.cpp/pull/35983), 2026-12-27) glm-dsaはランダム重みのみでテストされており、当該ドラフトモデルを用いた品質評価は未実施。

### D. 未確認事項

- glm-dsa実重みでの動作確認、推論速度（tok/s）の変化、品質評価は未確認。
- 第三者による再現は未確認。

### E. 次に確認すること

PRマージ後にGLM-5.4またはglm-dsa実重み＋DFlash2ドラフトモデルで--spec-type draft-dflash2を実行し、受理率・tok/s・出力品質を確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/35983](https://github.com/ggml-org/llama.cpp/pull/35983) · 確認 2026-12-27T10:30:14+09:00 — open・未マージのPR。glm-loop/glm-dsaでDFlashドラフトモデル向けの層入力記録を追加。test-llama-archs 167テスト通過、RTX PRO 6000 Blackwell上で920/1209ドラフト受理と記載。

## 検証データと実行記録

[入力データ](input.json) · [取得したメタデータ](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果（JSON）](result.json) · [実行記録](manifest.json)
