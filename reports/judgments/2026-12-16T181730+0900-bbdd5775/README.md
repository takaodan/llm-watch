# 検証レポート

**更新：2026-12-16 18:22:36 JST**

[最新の検証](../../README.md)

## 🆕 NEW · microsoft/Sico-GUI-2B

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] Microsoft Sico プロジェクトによる Android 向けマルチモーダル GUI エージェントモデル microsoft/Sico-GUI-2B が 2026-12-04 に重み公開（model.safetensors, BF16, gated=false, [出典](https://huggingface.co/microsoft/Sico-GUI-2B) , 2026-12-16）。Qwen/Qwen3.5-2B をベースに7ラウンドの Data-Model Co-Evolution（LoRA rank 16, alpha 32、言語モデル全線形層のみ学習し Vision Encoder と Projector は凍結、最終ラウンド153,048件）でファインチューニングされた非MoEの Dense 構成（総パラメータ数 2,213,241,664、コンテキスト長 262,144、[出典](https://huggingface.co/api/models/microsoft/Sico-GUI-2B) , [出典](https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/config.json) , [出典](https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/README.md) , 2026-12-16）。ライセンスは MIT（Model Card 記載および [出典](https://raw.githubusercontent.com/microsoft/Sico/main/LICENSE) 原文確認済み）かつベースモデル Qwen/Qwen3.5-2B の Apache License 2.0（[出典](https://huggingface.co/Qwen/Qwen3.5-2B/raw/main/LICENSE) , 2026-12-16）適用で原文上は商用利用可能。公式リポジトリ内に量子化版はないが、コミュニティによる GGUF（mmproj含む）および MLX 量子化版が公開済み（[出典](https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF/raw/main/BENCHMARKS.md) , 2026-12-16）。ランタイムは公式に vLLM 0.24.0 と Transformers 5.12.1 を検証環境として記載し、ベースアーキテクチャ qwen3_5 は llama.cpp（PR #19468）にも対応（[出典](https://github.com/vllm-project/vllm/releases/tag/v0.24.0) , [出典](https://github.com/huggingface/transformers/releases/tag/v5.12.1) , [出典](https://github.com/ggml-org/llama.cpp/pull/19468) , 2026-12-16）。

**判定理由：** \[事実\] 2.21B（BF16）の軽量マルチモーダル構成で MIT + ベース Apache 2.0 により商用利用可能であり、ベンダー報告では AndroidWorld 116タスクでベースモデル 12.1% から 41.1%（+29.0）へ大きく改善している（[出典](https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/README.md) , [出典](https://raw.githubusercontent.com/microsoft/Sico/main/LICENSE) , [出典](https://huggingface.co/Qwen/Qwen3.5-2B/raw/main/LICENSE) , 2026-12-16）。\[推論\] 一方で、AndroidWorld の独立した第三者再現、推論レイテンシ・tok/s、およびコミュニティ GGUF/MLX 量子化時の GUI 操作精度への影響が未確認であるため、導入価値を判断するには具体的な動作と性能の実測が必要である。

**評価環境：** \[事実\] 学習環境: 8 x NVIDIA H20、7ラウンド合計3.2日。公式推論・評価環境: Python 3.10+、2B BF16 格納可能な GPU、vLLM 0.24.0、Transformers 5.12.1、vllm serve --max-model-len 65536 --limit-mm-per-prompt '{"image": 5, "video": 1}' --default-chat-template-kwargs '{"enable_thinking": true}'、temperature=0、専用システムプロンプト（scale_factor=1000）および AndroidWorld（116タスク、3回平均）（[出典](https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/README.md) , 2026-12-16）。第三者量子化評価環境: NVIDIA H200、llama.cpp（-ngl 99）、WikiText-2 / Chat / Held-out テキスト（[出典](https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF/raw/main/BENCHMARKS.md) , 2026-12-16）。

### B. 性能報告と再現状況

- \[事実\] ベンダー主張（公式 Model Card）: AndroidWorld（116タスク、vLLM 0.24.0 + Transformers 5.12.1、最終チェックポイント3回評価平均）で Sico-GUI-2B のタスク成功率は 41.1%（ベース Qwen3.5-2B の 12.1% に対し +29.0）。同ファミリーの他サイズは 0.8B が 29.0%（ベース 12.4%, +16.7）、4B が 54.3%（ベース 37.4%, +17.0）、9B が 61.5%（ベース 45.4%, +16.1）（[出典](https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/README.md) , 2026-12-16）。
- \[事実\] 第三者測定（単独ソース・量子化テキスト品質のみ、GUIタスク再現ではない）: Xylolabs は NVIDIA H200 上の llama.cpp（-ngl 99）で BF16 参照モデル比のテキスト指標を測定し、Q4_K_M（1.232 GB）で WikiText-2 KL 0.026833 / top-1 91.22%、Q8_0（2.012 GB）で WikiText-2 KL 0.001676 / top-1 97.54% と報告している（[出典](https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF/raw/main/BENCHMARKS.md) , 2026-12-16）。AndroidWorld の公式タスク成功率に対する独立した第三者再現は未確認。

### C. 負の情報

- \[事実\] HF モデルリポジトリ直下に LICENSE ファイルが存在せず 404 を返すため、MIT 原文は親プロジェクト GitHub リポジトリ（[出典](https://raw.githubusercontent.com/microsoft/Sico/main/LICENSE) ）とベースモデル側（[出典](https://huggingface.co/Qwen/Qwen3.5-2B/raw/main/LICENSE) ）で個別に確認する必要がある（2026-12-16）。
- \[事実\] 公式 Model Card は、AndroidWorld のみで評価しており他アプリや実機での挙動は未検証であること、マルチステップ課題での実行間ばらつきが無視できないこと、複数ステップで誤差が蓄積し画面誤読や未完了タスクの完了誤報告が生じ得ることを既知の制限として明記している（[出典](https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/README.md) , 2026-12-16）。
- \[事実\] 公式 Model Card は、デスクトップや Web など Android 以外のプラットフォーム、および高リスク領域（法務・医療・金融）や人間監視なしの実アカウント端末を対象外とし、スクリーンショットや第三者テキスト経由の間接プロンプトインジェクション（XPIA）による情報漏えい・不正操作リスクを警告している（[出典](https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/README.md) , 2026-12-16）。

### D. 未確認事項

- \[事実\] AndroidWorld（116タスク）における独立した第三者による再現結果は未確認（2026-12-16）。
- \[事実\] 公式 Model Card および公開一次ソース上で、推論スループット（tok/s）、1ステップあたりレイテンシ、実測 VRAM 使用量は未確認（2026-12-16）。
- \[事実\] コミュニティ GGUF（Xylolabs 等）や MLX 量子化版で Android GUI 操作タスクを実行した際の成功率変化および llama.cpp 上での mmproj 動作精度は未確認（2026-12-16）。
- \[事実\] 根拠URL再照合による撤回事項は該当なし（2026-12-16）。

### E. 次の確認

\[推論\] 2B 規模の商用利用可能 GUI エージェントとして有用性が見込まれる一方、公式タスク再現と速度指標が未確認であるため、Android エミュレータ環境または固定スクリーンショット課題を用いて vLLM 0.24.0（BF16）および llama.cpp（Q8_0 / Q4_K_M + mmproj-BF16）で推論速度（tok/s、1ステップ応答時間）、メモリ使用量、座標クリック精度とタスク完遂率の劣化有無を同一条件で実測する。

### 出典

- [https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/README.md](https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/README.md) · 確認 2026-12-16T18:21:04+09:00 — 公式 Model Card 原文を確認。4サイズ公開、AndroidWorld 116タスク3回平均で 41.1%（ベース 12.1%, +29.0）、vLLM 0.24.0 + Transformers 5.12.1、MIT License と Qwen/Qwen3.5-2B ベースライセンス適用、既知制限と XPIA リスク記載を確認。
- [https://huggingface.co/api/models/microsoft/Sico-GUI-2B](https://huggingface.co/api/models/microsoft/Sico-GUI-2B) · 確認 2026-12-16T18:21:04+09:00 — HF API で重み公開（model.safetensors, gated=false）、safetensors 総パラメータ 2,213,241,664（BF16）、qwen3_5 タグ、リポジトリ内 GGUF なしを確認。
- [https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/config.json](https://huggingface.co/microsoft/Sico-GUI-2B/raw/main/config.json) · 確認 2026-12-16T18:21:04+09:00 — Qwen3_5ForConditionalGeneration、linear_attention と full_attention の24層ハイブリッド、max_position_embeddings 262144、transformers_version 5.12.1 を確認。
- [https://raw.githubusercontent.com/microsoft/Sico/main/LICENSE](https://raw.githubusercontent.com/microsoft/Sico/main/LICENSE) · 確認 2026-12-16T18:21:04+09:00 — Microsoft Sico 公式リポジトリの MIT License 原文を確認（商用利用・改変・再配布を無制限に許可）。
- [https://huggingface.co/Qwen/Qwen3.5-2B/raw/main/LICENSE](https://huggingface.co/Qwen/Qwen3.5-2B/raw/main/LICENSE) · 確認 2026-12-16T18:21:04+09:00 — ベースモデル Qwen/Qwen3.5-2B の Apache License 2.0 原文を確認。
- [https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF/raw/main/BENCHMARKS.md](https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF/raw/main/BENCHMARKS.md) · 確認 2026-12-16T18:21:05+09:00 — コミュニティ量子化版（Xylolabs/Sico-GUI-2B-GGUF）の H200 / llama.cpp 上でのテキスト KL・top-1 測定値（Q4_K_M 0.026833 / 91.22%, Q8_0 0.001676 / 97.54%）を確認。
- [https://github.com/ggml-org/llama.cpp/pull/19468](https://github.com/ggml-org/llama.cpp/pull/19468) · 確認 2026-12-16T18:21:08+09:00 — llama.cpp における Qwen3.5 シリーズ対応 PR #19468 を確認。
- [https://github.com/vllm-project/vllm/releases/tag/v0.24.0](https://github.com/vllm-project/vllm/releases/tag/v0.24.0) · 確認 2026-12-16T18:21:11+09:00 — 公式評価で使用された vLLM v0.24.0 リリースを確認。
- [https://github.com/huggingface/transformers/releases/tag/v5.12.1](https://github.com/huggingface/transformers/releases/tag/v5.12.1) · 確認 2026-12-16T18:21:13+09:00 — 公式評価で使用された Transformers v5.12.1 リリースを確認。

## 🆕 NEW · allenai/vernier

**🔴 対象外** · 検証完了

### A. 更新内容と判定

\[事実\] Allen Institute for AI（Ai2）による高解像度気象ダウンスケーリングモデル allenai/vernier が重み公開（PyTorch .pt 形式6チェックポイント、gated=false, [出典](https://huggingface.co/allenai/vernier) , [出典](https://huggingface.co/api/models/allenai/vernier) , 2026-12-16）。NOAA の 3 km HRRR 気象予報を 100 m グリッドの気温・露点・風速マップへ変換する気象専用 Transformer であり、テキストや音声は扱わない（Language(s): None. Vernier reads and produces gridded weather data, not text., [出典](https://huggingface.co/allenai/vernier/raw/main/README.md) , 2026-12-16）。パラメータ数は Vernier-Det が 129M、Vernier-Prob が 142M（非MoE、8ブロック幅512）、safetensors や GGUF・量子化版は未確認（[出典](https://huggingface.co/allenai/vernier/raw/main/README.md) , 2026-12-16）。ライセンスは OlmoEarth Artifact License 原文（[出典](https://huggingface.co/allenai/vernier/raw/main/LICENSE) , 2026-12-16）で、商用利用を一律禁止する条項はない一方、Section 2 で軍事・防衛・監視・警察および石油・天然ガス・鉱物採掘や森林伐採等の採取産業用途を禁止し、Section 3 で帰属表示と派生物への禁止条項継承を義務付けている（Model Card では研究・教育用途を意図と記載）。ランタイムは LLM 推論ランタイム非対応で専用 PyTorch コード（[出典](https://github.com/allenai/Vernier) , Python 3.12, PyTorch 2.11）を使用（2026-12-16）。

**判定理由：** \[事実\] 公式 Model Card および arXiv 論文アブストラクトで、テキストを扱わず 3 km HRRR 気象予報を 100 m 気象マップへ変換する 129M/142M パラメータの気象専用モデルであることが確認された（[出典](https://huggingface.co/allenai/vernier/raw/main/README.md) , [出典](https://export.arxiv.org/api/query?id_list=2611.39922) , 2026-12-16）。\[推論\] 監視対象範囲である LLM モデル・推論ランタイム（音声等含む）に該当しないため、対象外と判定する。

**評価環境：** \[事実\] 学習環境: NVIDIA H100 80GB（8基/run）および NVIDIA B200（4基/run）、6チェックポイント計約 610 H100 GPU 時間、学習データ 525 GB。推論環境: NVIDIA GPU 1基（40 km 領域で約 6 GB、1,000 km 領域で約 128 GiB）または CPU（低速）、Python 3.12、PyTorch 2.11、CUDA 12.8、チェックポイント 6.6 GB に加え学習データ由来の地形・土地被覆埋め込み層約 394 GB が必要（[出典](https://huggingface.co/allenai/vernier/raw/main/README.md) , 2026-12-16）。

### B. 性能報告と再現状況

- \[事実\] ベンダー主張（公式 Model Card・arXiv 2611.39922）: 2026年1–9月の operational/test（50,000サンプル、リードタイム3–48時間、tau=2.5 チェックポイント）での MAE は、風速が Vernier-Det 0.73 m/s・Vernier-Prob アンサンブル平均 0.67 m/s（HRRR 1.91, WeatherNext 3 1.32）、気温が 1.19 °C・1.18 °C（HRRR 1.67, WeatherNext 3 1.26）、露点が 1.52 °C・1.52 °C（HRRR 2.57, WeatherNext 3 1.46）（[出典](https://huggingface.co/allenai/vernier/raw/main/README.md) , 2026-12-16）。
- \[事実\] ベンダー主張（公式 Model Card・arXiv 2611.39922）: 学習外観測局の spatio_temporal/test（50,000サンプル）で Vernier-Prob アンサンブル平均は HRRR 比で風速誤差を 59%、気温誤差を 26%、露点誤差を 38% 削減し、近接局間風速相関 R_pair 0.41（次点 0.33）を達成（[出典](https://huggingface.co/allenai/vernier/raw/main/README.md) , [出典](https://export.arxiv.org/api/query?id_list=2611.39922) , 2026-12-16）。
- \[事実\] 第三者による独立した再現報告は未確認（2026-12-16）。

### C. 負の情報

- \[事実\] テキスト・音声・マルチモーダル言語を扱わない純粋なグリッド気象予報ダウンスケーリング専用モデルであり、監視対象（LLM モデル・推論ランタイム）のドメイン外である（[出典](https://huggingface.co/allenai/vernier/raw/main/README.md) , 2026-12-16）。
- \[事実\] OlmoEarth Artifact License Section 2 により軍事・防衛・監視・警察および採取産業（採掘・森林伐採等）での利用が禁止され、Section 3(c) により派生物の配布時にも同制限の継承義務があり、Section 4 に違反時および特許訴訟時の自動終了条項がある（[出典](https://huggingface.co/allenai/vernier/raw/main/LICENSE) , 2026-12-16）。
- \[事実\] 公式評価で露点 MAE は 1.52 °C と WeatherNext 3（1.46 °C）にやや劣り、強風や極端気温での誤差増大（強風の過小評価）、HRRR ドメイン外非対応、運用・安全性重視判断への非推奨、推論時の約 394 GB 外部データ依存が明記されている（[出典](https://huggingface.co/allenai/vernier/raw/main/README.md) , 2026-12-16）。
- \[事実\] 公式 GitHub リポジトリで zarr&lt;3 の依存制約が Earth2Studio 統合のブロッカーになっている旨の未解決 Issue が報告されている（[出典](https://github.com/allenai/Vernier/issues/74) , 2026-12-16）。

### D. 未確認事項

- \[事実\] 独立した第三者による気象予測精度の再現検証は未確認（2026-12-16）。
- \[事実\] 量子化版（GGUF 等）の存在は未確認（2026-12-16）。
- \[事実\] 根拠URL再照合による撤回事項は該当なし（2026-12-16）。

### E. 次の確認

\[推論\] LLM モデルおよび推論ランタイムの監視対象外であるため、追加検証や実測は不要とする。気象・地球科学ドメインの監視を別途設ける場合にのみ再評価する。

### 出典

- [https://huggingface.co/allenai/vernier/raw/main/README.md](https://huggingface.co/allenai/vernier/raw/main/README.md) · 確認 2026-12-16T18:21:14+09:00 — 公式 Model Card 原文を確認。気象ダウンスケーリング専用（not text）、Vernier-Det 129M / Vernier-Prob 142M、6チェックポイント、operational/test MAE（風速 0.67, 気温 1.18, 露点 1.52）、推論時 394 GB 地形・埋め込みデータ要件と制限を確認。
- [https://huggingface.co/allenai/vernier/raw/main/LICENSE](https://huggingface.co/allenai/vernier/raw/main/LICENSE) · 確認 2026-12-16T18:21:14+09:00 — OlmoEarth Artifact License 原文を確認。Section 1 の無償利用権、Section 2 の軍事・監視・採取産業禁止、Section 3 の帰属表示と制限継承義務、Section 4 の自動終了条項を確認。
- [https://huggingface.co/api/models/allenai/vernier](https://huggingface.co/api/models/allenai/vernier) · 確認 2026-12-16T18:21:14+09:00 — HF API で6チェックポイントの .pt ファイル公開、safetensors なし、gated=false を確認。
- [https://export.arxiv.org/api/query?id_list=2611.39922](https://export.arxiv.org/api/query?id_list=2611.39922) · 確認 2026-12-16T18:21:14+09:00 — 論文 arXiv:2611.39922 のタイトルとアブストラクトを確認（HRRR 比 MAE 削減率 59% / 26% / 38% 等）。
- [https://github.com/allenai/Vernier/issues/74](https://github.com/allenai/Vernier/issues/74) · 確認 2026-12-16T18:21:17+09:00 — 公式 GitHub Issue #74 で zarr&lt;3 依存制限による Earth2Studio 統合上の課題報告を確認。

## 🆕 NEW · allenai/Molmo3-4B

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] Allen Institute for AI（Ai2）による空間・3D 理解および 2D/3D グラウンディング特化型マルチモーダル VLM allenai/Molmo3-4B が重み公開（F32 safetensors 4分割、約 20 GB、gated=false, [出典](https://huggingface.co/allenai/Molmo3-4B) , [出典](https://huggingface.co/api/models/allenai/Molmo3-4B) , 2026-12-16）。Qwen/Qwen3-4B-Instruct-2507 と google/siglip2-so400m-patch14-384 をベースに専用の pointing head と 2ステップ拡散型 segmentation head を統合した非MoEの Dense 構成（総パラメータ数 4,876,182,016、テキスト最大コンテキスト長 16,384、[出典](https://huggingface.co/api/models/allenai/Molmo3-4B) , [出典](https://huggingface.co/allenai/Molmo3-4B/raw/main/config.json) , [出典](https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md) , 2026-12-16）。ライセンスは Apache 2.0（Model Card 明記、[出典](https://www.apache.org/licenses/LICENSE-2.0.txt) , [出典](https://raw.githubusercontent.com/allenai/molmo3/main/LICENSE) , ベース Qwen3-4B-Instruct-2507 も Apache 2.0: [出典](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/raw/main/LICENSE) , 2026-12-16）だが、Model Card に学習データの一部が学術・非商用研究限定である旨の重大な注意書きがある。公式リポジトリ内に量子化版はないが、コミュニティの MLX 4bit/8bit（[出典](https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit/raw/main/README.md) ）やパッチ前提の GGUF（[出典](https://huggingface.co/mu2solutions/Molmo3-4B-GGUF/raw/main/README.md) ）が存在（2026-12-16）。ランタイムは Transformers 5.26+（PR #51689 マージ済み）、mlx-vlm 0.8.3+（PR #2902 マージ済み）、公式 vLLM プラグイン molmo3-vllm（vllm==0.26.0 + vllm-omni==0.26.0）に対応。vLLM 本体 PR #73788（2026-12-14 マージ）は VLM 推論のみで 26個の grounding head テンソルを無視し、llama.cpp 本家は未対応（Issue #34191 オープン中）（[出典](https://api.github.com/repos/huggingface/transformers/pulls/51689) , [出典](https://api.github.com/repos/vllm-project/vllm/pulls/73788) , [出典](https://api.github.com/repos/ggml-org/llama.cpp/issues/34191) , [出典](https://api.github.com/repos/Neywa-Labs/mlx-vlm/pulls/2902) , 2026-12-16）。

**判定理由：** \[事実\] 4.88B（Dense）で 2D/3D グラウンディング（pointing・segmentation・深度・法線・3D ボックス）と画像・動画理解を単一モデルに統合し、ベンダー報告では Depth-Eval 83.6 や RefDet3D-Eval 63.6 等で大型モデルや API モデルを上回るスコアを示している（[出典](https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md) , 2026-12-16）。\[推論\] 一方で、公式ベンチマークの第三者再現が未確認であることに加え、ランタイムごとの機能差（vLLM 本体の grounding 非対応、llama.cpp 本家未対応、Transformers の未マージバグ修正）、Q4 量子化時の pointing 劣化報告、および非商用学習データ混在の注意書きがあるため、実環境での動作・精度・速度の実測と利用規約の精査が不可欠である。

**評価環境：** \[事実\] 学習環境: NVIDIA B300 約 4,000 GPU 時間（ステージあたり 32–64 GPU、約3日）。公式推論要件: 推奨 GPU 16 GB 以上（fp32 重みディスク約 20 GB、推論時 bf16 読み込み可）、Python 3.10+、PyTorch &gt;= 2.10（2.11 テスト済み）、transformers &gt;= 5.26、動画は torchcodec &gt;= 0.11。公式 vLLM プラグイン環境: vllm==0.26.0、vllm-omni==0.26.0、H100 1基（32並列）。第三者検証環境: mu2solutions は CPU（-ngl 0, llama.cpp 4fc4ec554 + molmo3-port.patch）、VisualInference は Mac mini M4 Pro 48 GB（mlx-vlm 0.8.3）（[出典](https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md) , [出典](https://raw.githubusercontent.com/allenai/molmo3-vllm/main/README.md) , [出典](https://huggingface.co/mu2solutions/Molmo3-4B-GGUF/raw/main/README.md) , [出典](https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit/raw/main/README.md) , 2026-12-16）。

### B. 性能報告と再現状況

- \[事実\] ベンダー主張（公式 Model Card）: 空間・3D ベンチマークで Molmo3-4B は Depth-Eval 83.6 δ1.25（最良 API Gemini 4 Argon 62.0、最良オープン Qwen3.8-27B 36.7）、NYUv2 法線 &lt;11.25° 67.7（55.9 / 16.1）、2D MVP-Eval Loc. J_src 84.3（68.8 / 7.9）、3D MVP-Eval 65.7（12.3 / -3.3）、PixMo-Points2 F1 86.4（89.0 / 69.8）、RefDet3D-Eval LET F1 63.6（21.3 / 13.0）、Spatial 7ベンチマーク平均 64.5（70.6 / 55.1）、ロボット操作 LIBERO 98.2%・RoboTwin 2.0 Hard 28.7%（Qwen3.5-4B 16.3%）。一般能力は Image QA 11種平均 81.8（Molmo2-4B 80.4）、Multi-image QA 3種平均 62.6（57.8）、Short video QA 75.2（75.3）、Long video QA 62.0（64.5）（[出典](https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md) , 2026-12-16）。
- \[事実\] ベンダー主張（公式 Model Card・推論速度）: H100 1基で公式 vLLM 実装（molmo3-vllm）を同時32リクエストで稼働した際、画像リクエストは 1.5–4.5 秒（TTFT 0.35–0.55 秒）、短文の pointing/segmentation（20–30トークン）は約 1.5 秒、キャプション等の長文出力は 17–21 ms/output token、128フレーム動画1リクエストは約 8 秒（[出典](https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md) , 2026-12-16）。
- \[事実\] 第三者検証（独立ソース1・llama.cpp 非公式移植の参照一致パリティ検証、公式ベンチマーク再現ではない）: mu2solutions は llama.cpp コミット 4fc4ec554 への 43コミットパッチと CPU 実行（-ngl 0, --no-mmproj-offload）で元チェックポイントと比較し、f16 で 40ケース中 39/40 のトークン・pick 三つ組完全一致、3D 4/4、セグメンテーションマスクは参照ラスタとバイト単位一致（IoU 1.0, 31,488 px）と報告。一方で 10ケース pointing サブセットでは Q8_0・Q6_K が 8/10 なのに対し Q4_K_M は 4/10 picks へ急落し pointing 非推奨と報告（[出典](https://huggingface.co/mu2solutions/Molmo3-4B-GGUF/raw/main/README.md) , [出典](https://api.github.com/repos/ggml-org/llama.cpp/issues/34191) , 2026-12-16）。
- \[事実\] 第三者検証（独立ソース2・Apple Silicon 速度スモークテスト、公式ベンチマーク再現ではない）: VisualInference は Mac mini（M4 Pro, 48 GB）上の mlx-vlm 0.8.3（greedy decoding、1k トークン未満スモークテスト）で、4bit 量子化版（3.7 GiB、平均 6.51 bpw、embedding・vision・pointing/segmentation head は bf16 維持）が 55.2 tok/s・ピークメモリ 5.2 GiB、8bit 版（5.6 GiB）が 38.0 tok/s・ピークメモリ 7.1 GiB と報告（精度検証は未実施と明記）（[出典](https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit/raw/main/README.md) , 2026-12-16）。公式 3D・グラウンディングベンチマーク値の独立した第三者再現は未確認。

### C. 負の情報

- \[事実\] ライセンス・商用利用上の重大注意点: モデル重みのライセンスは Apache 2.0 だが、HF リポジトリ直下に LICENSE ファイルがなく（404）、Model Card に「学術および非商用研究利用限定のサードパーティデータセットで学習されており、用途適合性は利用者が各データソースを確認する必要がある」旨が明記されている（[出典](https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md) , 2026-12-16）。
- \[事実\] 機能回帰・制限: 公式評価で長動画 QA が Molmo2-4B（64.5）から Molmo3-4B（62.0）へ低下（長文脈学習ステージ省略のため）。またコーディング・ツール利用・コンピュータ操作等のエージェント用途や、インターリーブ画像/テキスト入力、動画と画像の混在入力は対象外（[出典](https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md) , 2026-12-16）。
- \[事実\] 安全性ベンチマーク上の懸念: 公式評価で攻撃成功率（ASR、低いほど良）が HoliSafe-Bench 67.6%、USB（base）46.7%、MM-SafetyBench（有害語句のタイポグラフィ画像）33–41% と高く、有害性が画像側のみにある場合は拒否しにくいと明記されている（[出典](https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md) , 2026-12-16）。
- \[事実\] ランタイムの未解決不具合・互換性問題: Transformers 側では混合画像/動画バッチでのプーリング変化バグ（Issue #51734）、画像端でのパディングサブパッチ選択による点欠落修正（PR #51793）、空グラウンディング後処理修正（PR #51843）がいずれも未マージ（[出典](https://api.github.com/repos/huggingface/transformers/issues/51734) , [出典](https://api.github.com/repos/huggingface/transformers/pulls/51793) , [出典](https://api.github.com/repos/huggingface/transformers/pulls/51843) , 2026-12-16）。公式 vLLM プラグイン molmo3-vllm は transformers&gt;=5.26 と vllm-omni の diffusers 依存が衝突する旨を明記しており、vLLM 本体 PR #73788 は grounding head を未サポート（26テンソル無視）。また公式学習コードリポジトリ allenai/molmo3 は「Code coming soon.」のまま未公開（[出典](https://raw.githubusercontent.com/allenai/molmo3-vllm/main/README.md) , [出典](https://api.github.com/repos/vllm-project/vllm/pulls/73788) , [出典](https://raw.githubusercontent.com/allenai/molmo3/main/README.md) , 2026-12-16）。
- \[事実\] llama.cpp 本家は未対応で 43コミットの非公式パッチが必要であり、mu2solutions の検証では Q4_K_M 量子化で pointing 精度が 4/10 picks へ大幅に劣化し pointing 用途非推奨、かつビジョンエンコーダの GPU オフロード非対応（--no-mmproj-offload 必須）と報告されている（[出典](https://huggingface.co/mu2solutions/Molmo3-4B-GGUF/raw/main/README.md) , [出典](https://api.github.com/repos/ggml-org/llama.cpp/issues/34191) , 2026-12-16）。

### D. 未確認事項

- \[事実\] 公式 Model Card に記載された 3D 理解・グラウンディング・ロボット操作ベンチマーク値に対する独立した第三者再現は未確認（2026-12-16）。
- \[事実\] 学習に用いられた「学術・非商用研究限定」サードパーティデータセットの具体範囲が商用利用の法的可否に与える影響は、技術レポートおよび個別データセット規約の精査が未了のため未確認（2026-12-16）。
- \[事実\] MLX 量子化版（4bit/8bit）における pointing・segmentation・3D 推定精度の劣化有無は未確認（2026-12-16）。
- \[事実\] 根拠URL再照合による撤回事項は該当なし（2026-12-16）。

### E. 次の確認

\[推論\] 4B 規模で 2D/3D グラウンディングと一般 VLM 能力を統合した重要候補であるため、第一に用途が商用を含む場合は技術レポートの学習データセット構成を確認して非商用データ起因の利用可否を精査し、第二に利用想定ランタイム（Transformers 5.26+ 修正PR反映後、molmo3-vllm、または mlx-vlm 0.8.3）上で bf16 と量子化版（8bit/4bit）の pointing・マスク・3D 推定精度および推論速度・メモリを同一課題で実測比較する。

### 出典

- [https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md](https://huggingface.co/allenai/Molmo3-4B/raw/main/README.md) · 確認 2026-12-16T18:21:17+09:00 — 公式 Model Card 原文を確認。3D/空間・一般能力・安全性評価テーブル、H100 32並列速度報告、Transformers&gt;=5.26 と molmo3-vllm（vllm==0.26.0 / vllm-omni==0.26.0）要件、Apache 2.0 記載と非商用研究限定データセット学習の注意書きを確認。
- [https://huggingface.co/api/models/allenai/Molmo3-4B](https://huggingface.co/api/models/allenai/Molmo3-4B) · 確認 2026-12-16T18:21:18+09:00 — HF API で F32 safetensors 4分割公開、総パラメータ 4,876,182,016、gated=false、リポジトリ内 GGUF なしを確認。
- [https://huggingface.co/allenai/Molmo3-4B/raw/main/config.json](https://huggingface.co/allenai/Molmo3-4B/raw/main/config.json) · 確認 2026-12-16T18:21:18+09:00 — Molmo3ForConditionalGeneration、max_position_embeddings 16384、mask_diffusion_steps 2、25層 vision / 36層 text 構成を確認。
- [https://www.apache.org/licenses/LICENSE-2.0.txt](https://www.apache.org/licenses/LICENSE-2.0.txt) · 確認 2026-12-16T18:21:18+09:00 — Apache License 2.0 原文を確認。
- [https://raw.githubusercontent.com/allenai/molmo3/main/LICENSE](https://raw.githubusercontent.com/allenai/molmo3/main/LICENSE) · 確認 2026-12-16T18:21:18+09:00 — 公式 GitHub リポジトリ allenai/molmo3 の Apache License 2.0 原文を確認。
- [https://raw.githubusercontent.com/allenai/molmo3/main/README.md](https://raw.githubusercontent.com/allenai/molmo3/main/README.md) · 確認 2026-12-16T18:21:18+09:00 — allenai/molmo3 README で学習・利用コードが Code coming soon. として未公開であることを確認。
- [https://raw.githubusercontent.com/allenai/molmo3-vllm/main/README.md](https://raw.githubusercontent.com/allenai/molmo3-vllm/main/README.md) · 確認 2026-12-16T18:21:18+09:00 — molmo3-vllm README で vllm==0.26.0 / vllm-omni==0.26.0 要件と transformers&gt;=5.26 との diffusers 依存衝突回避手順を確認。
- [https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/raw/main/LICENSE](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/raw/main/LICENSE) · 確認 2026-12-16T18:21:18+09:00 — ベース LLM Qwen/Qwen3-4B-Instruct-2507 の Apache License 2.0 原文を確認。
- [https://api.github.com/repos/huggingface/transformers/pulls/51689](https://api.github.com/repos/huggingface/transformers/pulls/51689) · 確認 2026-12-16T18:21:18+09:00 — Transformers PR #51689（Add molmo3）が 2026-12-03 にマージ済みであることを確認。
- [https://api.github.com/repos/huggingface/transformers/issues/51734](https://api.github.com/repos/huggingface/transformers/issues/51734) · 確認 2026-12-16T18:21:18+09:00 — Transformers Issue #51734（混合画像/動画バッチで画像プーリングが変わる不具合）がオープン中であることを確認。
- [https://api.github.com/repos/huggingface/transformers/pulls/51793](https://api.github.com/repos/huggingface/transformers/pulls/51793) · 確認 2026-12-16T18:21:18+09:00 — Transformers PR #51793（画像端サブパッチ選択バグ修正）が未マージであることを確認。
- [https://api.github.com/repos/huggingface/transformers/pulls/51843](https://api.github.com/repos/huggingface/transformers/pulls/51843) · 確認 2026-12-16T18:21:19+09:00 — Transformers PR #51843（空グラウンディング後処理修正）が未マージであることを確認。
- [https://api.github.com/repos/vllm-project/vllm/pulls/73788](https://api.github.com/repos/vllm-project/vllm/pulls/73788) · 確認 2026-12-16T18:21:19+09:00 — vLLM 本体 PR #73788 が 2026-12-14 にマージ済みであり、VLM 推論のみで 26個の grounding head テンソルを無視する設計であることを確認。
- [https://api.github.com/repos/ggml-org/llama.cpp/issues/34191](https://api.github.com/repos/ggml-org/llama.cpp/issues/34191) · 確認 2026-12-16T18:21:19+09:00 — llama.cpp Issue #34191 がオープン中であり、本家未対応・コミット 4fc4ec554 向けパッチ（43コミット）段階であることを確認。
- [https://huggingface.co/mu2solutions/Molmo3-4B-GGUF/raw/main/README.md](https://huggingface.co/mu2solutions/Molmo3-4B-GGUF/raw/main/README.md) · 確認 2026-12-16T18:21:19+09:00 — mu2solutions/Molmo3-4B-GGUF README で CPU 参照パリティ（39/40 一致、マスクバイト一致）と Q4_K_M での pointing 劣化（4/10 picks）および --no-mmproj-offload 必須を確認。
- [https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit/raw/main/README.md](https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit/raw/main/README.md) · 確認 2026-12-16T18:21:19+09:00 — VisualInference/Molmo3-4B-MLX-4bit README で M4 Pro 48 GB / mlx-vlm 0.8.3 上の速度（4bit 55.2 tok/s・5.2 GiB、8bit 38.0 tok/s・7.1 GiB）と精度未検証を確認。
- [https://api.github.com/repos/Neywa-Labs/mlx-vlm/pulls/2902](https://api.github.com/repos/Neywa-Labs/mlx-vlm/pulls/2902) · 確認 2026-12-16T18:21:19+09:00 — Neywa-Labs/mlx-vlm PR #2902（Add native Molmo3 support）がマージ済み（v0.8.3 収録）であることを確認。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
