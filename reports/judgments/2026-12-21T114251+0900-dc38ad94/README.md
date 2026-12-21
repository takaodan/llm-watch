# 検証レポート

**更新：2026-12-21 11:43:53 JST**

[最新の検証](../../README.md)

## 🆕 NEW · \[MM\]\[Perf\]\[CG\] Support ViT full CUDA graph for LLaVA-1.5 (CLIP/Siglip towers)

**🔵 要検討** · 検証完了

### A. 更新内容と判定

LlavaForConditionalGeneration（LLaVA-1.5およびCLIP/Siglipビジョンタワーを持つ類似モデル）に対し、ViTエンコーダのフルCUDA Graphキャプチャ・リプレイ対応を追加するオープンPR（未マージ）。Pixtral-HF可変解像度入力、パイプライン並列ステージ分割、CPUオフロード、動的FP8エンコーダアテンション時は無効化される。

**判定理由：** \[事実\] 対象PRはvLLMのLLaVA-1.5向けViTエンコーダCUDA Graph対応であり、現在open（未マージ）である。\[推論\] マルチモーダル推論のホスト側カーネル起動オーバーヘッド削減に有効な機能追加だが、未マージかつ性能数値が未確認のため要検討とする。

**評価環境：** NVIDIA GPU、vLLMマルチモーダル推論（LLaVA-1.5 / CLIP / Siglipビジョンタワー、画像モダリティ、--max-model-len 4096等の構成）。

### B. 性能報告と再現状況

- \[事実\] 投稿者主張: 1-4画像などの典型的なリクエストにおいて、高速GPU上ではEager実行がホスト側のカーネル起動律速となるため、SupportsEncoderCudaGraphを実装して高速化を図る ([出典](https://github.com/vllm-project/vllm/pull/76000))
- \[事実\] 独立再現: 第三者による性能再現報告は確認されていない ([出典](https://github.com/vllm-project/vllm/pull/76000))

### C. 負の情報

- 未マージ（open状態）であり、収録リリースはない。

### D. 未確認事項

- 具体的なベンチマーク数値（速度向上率）は未確認。
- 第三者による独立再現の有無は未確認。

### E. 次の確認

PRのマージ状況と、マージ後の実測ベンチマーク（Eager実行とのレイテンシ・スループット比較）を確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/76000](https://github.com/vllm-project/vllm/pull/76000) · 確認 2026-12-21T11:43:33+09:00 — state=open, merged=Falseを確認。LlavaForConditionalGenerationへのSupportsEncoderCudaGraph実装および除外条件（Pixtral-HF可変解像度、PP分割、CPUオフロード、動的FP8）を確認。

## 🆕 NEW · cuda : use four rows per block for large four-column K-quant MMVQ on SM75

**🟢 要実測** · 検証完了

### A. 更新内容と判定

CUDAバックエンドにおいて、SM75（Turing）上の大きな4列Q4_K・Q5_K・Q6_K MMVQ（MおよびKが4096以上、Mが4の倍数）でブロックあたり2行ではなく4行を使用する最適化を追加するオープンPR（未マージ）。

**判定理由：** \[事実\] 投稿者測定でRTX 2080 Ti上のpp128が81.24から92.62 tokens/sへ改善している一方、PRは未マージで他GPUやフルCIが未実施である。\[推論\] SM75環境でのプロンプト処理高速化が期待できるため、マージ後の実測確認が必要と判断し要実測とする。

**評価環境：** Linux、i7-13700K、CUDA 13.1、NVIDIA GeForce RTX 2080 Ti (SM75, 22 GiB)、Muse-Glimmer-1.5-30B-Uncensored-Q5_K_M.gguf (ngl=999, fa=on, b=4, ub=4)。

### B. 性能報告と再現状況

- \[事実\] 投稿者主張: Linux (i7-13700K, CUDA 13.1) 環境のRTX 2080 Ti (22 GiB) にて、Glimmer 30B Q5_K_M (n_batch=4, n_ubatch=4, fa=1) のpp128が81.24 ± 0.13から92.62 tokens/sへ向上し、tg32は26.98 ± 0.01から27.00 tokens/sであった ([出典](https://github.com/ggml-org/llama.cpp/pull/35297))
- \[事実\] 独立再現: 第三者による性能再現報告は確認されていない ([出典](https://github.com/ggml-org/llama.cpp/pull/35297))

### C. 負の情報

- 未マージ（open状態）であり、投稿者自身もフルCIや他のTuringカードでのテストは未実施と明記している。
- 小さなドット積では大きいタイルにより性能が回帰する可能性があるため、M&gt;=4096かつK&gt;=4096かつM%4==0の条件で制限されている。

### D. 未確認事項

- 他のSM75（Turing）GPUでの性能およびフルCIの結果は未確認。
- 第三者による独立再現の有無は未確認。

### E. 次の確認

PRのマージ状況と、他のSM75 GPUおよび異なるバッチサイズ・モデルでの独立実測を確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/35297](https://github.com/ggml-org/llama.cpp/pull/35297) · 確認 2026-12-21T11:43:34+09:00 — state=open, merged=Falseを確認。SM75向け4行MMVQ最適化の条件とRTX 2080 Tiでのllama-bench結果（pp128: 81.24-&gt;92.62, tg32: 26.98-&gt;27.00）を確認。

## 🆕 NEW · CUDA: MMQ re-quant iq2_s to q8_0 on load

**🟢 要実測** · 検証完了

### A. 更新内容と判定

CUDA MMQカーネルにおいて、ロード時にIQ2_S（サイズ16ブロック）をQ8_0（サイズ32ブロック）へ再量子化する変更を実装したマージ済みPR（2026-12-20T18:26:04Zにマージ）。

**判定理由：** \[事実\] 2026-12-20にマージ済みであり、中〜大バッチサイズでのpp2048高速化と引き換えに小バッチサイズでの速度低下およびKLD微増が報告されている。\[推論\] 実運用でのバッチサイズと許容精度に応じたトレードオフ確認が必要なため要実測とする。

**評価環境：** CUDA MMQカーネル、RTX 3090 (cc86, 1200 MHz固定) / RTX 4090 (cc89, 2310 MHz固定) / RTX 5090 (cc120, 2602 MHz固定)、llama 8B IQ2_M (2.7 bpw)、pp2048、batch size 16〜512。

### B. 性能報告と再現状況

- \[事実\] 投稿者主張: llama 8B IQ2_M (2.7 bpw) pp2048において、大きいバッチサイズ（bs=64〜512）でRTX 3090 (1200 MHz固定) が+7.55%〜+14.71%、RTX 4090 (2310 MHz固定) が+6.94%〜+13.85%、RTX 5090 (2602 MHz固定) が+10.82%〜+22%台の高速化を示した ([出典](https://github.com/ggml-org/llama.cpp/pull/35307))
- \[事実\] 独立再現: 第三者による性能再現報告は確認されていない ([出典](https://github.com/ggml-org/llama.cpp/pull/35307))

### C. 負の情報

- 丸め誤差の増加が報告されている（LLaMA 3 8b KLD vs. FP16が0.344695から0.345235へ増加）。
- 小バッチサイズ（bs=16, 32）ではRTX 3090で-4.58% / -0.21%、RTX 4090で-4.60% / -0.88%の速度低下が報告されている。

### D. 未確認事項

- 第三者による独立再現の有無は未確認。
- 収録リリース番号は未確認。

### E. 次の確認

収録リリースでの実機環境におけるIQ2_S/IQ2_Mモデルの速度と出力品質（KLD増加の影響）を実測する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/35307](https://github.com/ggml-org/llama.cpp/pull/35307) · 確認 2026-12-21T11:43:34+09:00 — state=closed, merged=True (2026-12-20T18:26:04Z)を確認。RTX 3090/4090/5090でのpp2048ベンチマーク数値およびLLaMA 3 8b KLD変化（0.344695-&gt;0.345235）を確認。

## 🆕 NEW · model : GPT-NeoX use exact GELU from hidden_act metadata (fixes #31456)

**🔴 対象外** · 検証完了

### A. 更新内容と判定

GPT-NeoX / Pythiaモデルの活性化関数をGGUFメタデータ（gptneox.hidden_activation）から読み取り、正確なerf GELU（LLM_FFN_GELU_ERF）を使用する修正PR（#31456対応）だが、#33441との重複により未マージでクローズ。

**判定理由：** \[事実\] 本PRは #33441 との重複を理由に未マージのままクローズされている。\[推論\] 取り込まれない重複PRであるため検証対象外とする。

**評価環境：** llama.cpp モデル変換・グラフ構築（GPT-NeoX / Pythia）。

### B. 性能報告と再現状況

- \[事実\] 投稿者主張: 適切なメタデータを持つPythiaモデルでtransformersのperplexityと一致する ([出典](https://github.com/ggml-org/llama.cpp/pull/35309))
- \[事実\] 独立再現: コメントにてDuplicate of #33441として未マージでクローズされたことが確認された ([出典](https://github.com/ggml-org/llama.cpp/pull/35309))

### C. 負の情報

- Duplicate of #33441 のため未マージでクローズ（merged=False）されている。

### D. 未確認事項

- 重複先 #33441 の詳細な実装状況およびマージ状況は本候補の範囲外のため未確認。

### E. 次の確認

必要であれば重複先である #33441 の状態を確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/35309](https://github.com/ggml-org/llama.cpp/pull/35309) · 確認 2026-12-21T11:43:35+09:00 — state=closed, merged=Falseを確認。コメント欄で「Duplicate of #33441」としてクローズされていることを確認。

## 🆕 NEW · b13539

**🔵 要検討** · 検証完了

### A. 更新内容と判定

llama.cpp リリース b13539（2026-12-20T10:44:28Z公開）。主な変更として、X2 EliteおよびAdreno A8X上のOpenCLにおける投機的デコード検証パス（#35161）を収録。

**判定理由：** \[事実\] Snapdragon X2 Elite / Adreno A8X向けのOpenCL投機的デコード検証パスが公式リリースb13539に収録された。\[推論\] 特定アクセラレータ向けの機能追加であり、用途に応じて検討価値があるため要検討とする。

**評価環境：** Snapdragon X2 Elite / Adreno A8X（OpenCLバックエンド）、および各種ビルド済みバイナリ（macOS arm64, Ubuntu CPU/Vulkan/CUDA 12.8/CUDA 13.5/OpenVINO/SYCL, Linux arm64 Snapdragon等）。

### B. 性能報告と再現状況

- \[事実\] 投稿者主張: リリースノートに「opencl: speculative decoding verify path on X2 Elite and Adreno A8X (#35161)」が含まれる ([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13539))
- \[事実\] 独立再現: リリースノート単体には性能ベンチマークや第三者再現の記載はない ([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13539))

### C. 負の情報

- リリースノート上で、macOS Apple Silicon (arm64, KleidiAI enabled)（#23780）および Ubuntu x64 (ROCm 10.0)（#35094）のバイナリ配布がDISABLEDとなっている。

### D. 未確認事項

- #35161による投機的デコードの具体的な速度向上率はリリースノート上では未確認。

### E. 次の確認

OpenCL（Adreno A8X / X2 Elite）環境での投機的デコード性能が必要な場合は #35161 の詳細と実測を確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13539](https://github.com/ggml-org/llama.cpp/releases/tag/b13539) · 確認 2026-12-21T11:43:36+09:00 — b13539 (2026-12-20T10:44:28Z) の公開、#35161の収録、およびKleidiAI有効macOS版・ROCm 10.0 Ubuntu版のDISABLED表記を確認。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
