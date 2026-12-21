# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-21 11:43:53 | 2026-12-21T11:43:36+09:00 | 2026-12-21T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 2件 | 2件 | 0件 | 1件 |

vLLMおよびllama.cppのPR 4件とリリース1件を一次ソースで確認した。llama.cpp PR #35307（CUDA MMQのIQ2_S-&gt;Q8_0再量子化）はマージ済みで中〜大バッチの高速化と小バッチ・KLDのトレードオフがあるため要実測、オープンPRのllama.cpp #35297（SM75向けMMVQ最適化）は要実測、vLLM #76000（LLaVA-1.5 ViT CUDA Graph）とllama.cppリリースb13539（OpenCL投機的デコード検証パス収録）は要検討、重複クローズされたllama.cpp #35309は対象外と判定した。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [\[MM\]\[Perf\]\[CG\] Support ViT full CUDA graph for LLaVA-1.5 (CLIP/Siglip towers)](https://github.com/vllm-project/vllm/pull/76000) | LlavaForConditionalGeneration（LLaVA-1.5およびCLIP/Siglipビジョンタワーを持つ類似モデル）に対し、ViTエンコーダのフルCUDA Graphキャプチャ・リプレイ対応を追加するオープンPR（未マージ）。Pixtral-HF可変解像度入… | 🔵 要検討 | NVIDIA GPU、vLLMマルチモーダル推論（LLaVA-1.5 / CLIP / Siglipビジョンタワー、画像モダリティ、--max-model-len 4096等の構成）。 |
| 🆕 NEW [cuda : use four rows per block for large four-column K-quant MMVQ on SM75](https://github.com/ggml-org/llama.cpp/pull/35297) | CUDAバックエンドにおいて、SM75（Turing）上の大きな4列Q4_K・Q5_K・Q6_K MMVQ（MおよびKが4096以上、Mが4の倍数）でブロックあたり2行ではなく4行を使用する最適化を追加するオープンPR（未マージ）。 | 🟢 要実測 | Linux、i7-13700K、CUDA 13.1、NVIDIA GeForce RTX 2080 Ti (SM75, 22 GiB)、Muse-Glimmer-1.5-30B-Uncensored-… |
| 🆕 NEW [CUDA: MMQ re-quant iq2_s to q8_0 on load](https://github.com/ggml-org/llama.cpp/pull/35307) | CUDA MMQカーネルにおいて、ロード時にIQ2_S（サイズ16ブロック）をQ8_0（サイズ32ブロック）へ再量子化する変更を実装したマージ済みPR。 | 🟢 要実測 | CUDA MMQカーネル、RTX 3090 (cc86, 1200 MHz固定) / RTX 4090 (cc89, 2310 MHz固定) / RTX 5090 (cc120, 2602 MHz固定… |
| 🆕 NEW [model : GPT-NeoX use exact GELU from hidden_act metadata (fixes #31456)](https://github.com/ggml-org/llama.cpp/pull/35309) | GPT-NeoX / Pythiaモデルの活性化関数をGGUFメタデータ（gptneox.hidden_activation）から読み取り、正確なerf GELU（LLM_FFN_GELU_ERF）を使用する修正PR（#31456対応）だが、#33441との重複により未マージでク… | 🔴 対象外 | llama.cpp モデル変換・グラフ構築（GPT-NeoX / Pythia）。 |
| 🆕 NEW [b13539](https://github.com/ggml-org/llama.cpp/releases/tag/b13539) | llama.cpp リリース b13539。主な変更として、X2 EliteおよびAdreno A8X上のOpenCLにおける投機的デコード検証パス（#35161）を収録。 | 🔵 要検討 | Snapdragon X2 Elite / Adreno A8X（OpenCLバックエンド）、および各種ビルド済みバイナリ（macOS arm64, Ubuntu CPU/Vulkan/CUDA 12… |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-21T114251+0900-dc38ad94/README.md)**

- **\[MM\]\[Perf\]\[CG\] Support ViT full CUDA graph for LLaVA-1.5 (CLIP/Siglip towers)：** 未確認 — 具体的なベンチマーク数値（速度向上率）は未確認。／第三者による独立再現の有無は未確認。
- **cuda : use four rows per block for large four-column K-quant MMVQ on SM75：** 未確認 — 他のSM75（Turing）GPUでの性能およびフルCIの結果は未確認。／第三者による独立再現の有無は未確認。
- **CUDA: MMQ re-quant iq2_s to q8_0 on load：** 未確認 — 第三者による独立再現の有無は未確認。／収録リリース番号は未確認。
- **model : GPT-NeoX use exact GELU from hidden_act metadata (fixes #31456)：** 未確認 — 重複先 #33441 の詳細な実装状況およびマージ状況は本候補の範囲外のため未確認。
- **b13539：** 未確認 — #35161による投機的デコードの具体的な速度向上率はリリースノート上では未確認。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
| 2026-12-21 11:42 JST | 5件 | [検証レポート](judgments/2026-12-21T114251+0900-dc38ad94/README.md) |
| 2026-12-21 10:30 JST | 5件 | [検証レポート](judgments/2026-12-21T103001+0900-0a13532e/README.md) |
| 2026-12-17 16:59 JST | 5件 | [検証レポート](judgments/2026-12-17T165949+0900-a8793cc7/README.md) |
| 2026-12-16 18:17 JST | 3件 | [検証レポート](judgments/2026-12-16T181730+0900-bbdd5775/README.md) |
| 2026-12-06 12:31 JST | 20件 | [検証レポート](judgments/2026-12-06T123143+0900-103c631d/README.md) |
| 2026-12-06 12:22 JST | 20件 | [検証レポート](judgments/2026-12-06T122252+0900-e0a066f4/README.md) |
| 2026-12-03 15:29 JST | 17件 | [検証レポート](judgments/2026-12-03T152925+0900-64434d1a/README.md) |
| 2026-12-03 15:26 JST | 2件 | [検証レポート](judgments/2026-12-03T152634+0900-1f24ad62/README.md) |
| 2026-12-03 | llama.cppのリリース2件 | [要検討2件](judgments/2026-12-03-manual-01/README.md) |
