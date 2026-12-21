# 検証レポート

**更新：2026-12-21 13:12:39 JST**

[最新の検証](../../README.md)

## 🆕 NEW · Zero-LLM Cross-Lingual Graph-Constrained MCP Dispatch: Non-Bijective Statutory Chaining, Split-Conformal Abstention, and the Linear-Readout Expressivity Dichotomy

**🔴 対象外** · 検証完了

### A. 更新内容と判定

\[事実\] 22のインド公用語を対象とした型付きMCPツールへのクエリルーティングおよび法定条文の非全単射連鎖・判例検索向けに、組み込みRustプロパティグラフフレームワーク（JanSetu-Graph on Samyama-Graph）を用いたZero-LLMの5モード・スキーマコンパイルNLQ/MCPスペクトラムを提案するarXiv論文（[出典](https://arxiv.org/abs/2612.29724v1)、2026-12-21T13:12:22+09:00確認）。

**判定理由：** \[事実\] 本論文はZero-LLMのグラフベースMCPディスパッチおよびNLQフレームワークに関する研究であり、LLMモデル本体や推論ランタイムではない（[出典](https://arxiv.org/abs/2612.29724v1)）。\[推論\] 監視対象であるLLMモデル・推論ランタイムの範囲外であるため対象外と判定。

**評価環境：** 24言語、589件の最高裁判決、31個のバイオメディカルツール、11グラフ（2.85Mノード、5.80Mエッジ）上の821ライブDBクエリ（論文アブストラクト記載、ハードウェア詳細はアブストラクトに記載なし）。

### B. 性能報告と再現状況

- \[事実\] 投稿者（著者）主張: 24言語で96.43--100.0%のディスパッチ精度を1.489 msで達成、BNSおよび判例リコール100.0%、biomedical Mode 2精度97.5%、11グラフ（2.85Mノード、5.80Mエッジ）上の821ライブDBクエリで67.76%精度を23.29 msで達成（7.6B Cypherの21.50%に対し70.36%）（[出典](https://arxiv.org/abs/2612.29724v1)）。
- \[事実\] 独立再現: 未確認（論文アブストラクトのみ確認）。

### C. 負の情報

- 該当なし

### D. 未確認事項

- 重みの公開有無、ライセンス、パラメータ数、量子化版有無、主要ランタイム対応状況、独立再現の有無は論文アブストラクトからは未確認（Zero-LLMフレームワークのためモデル固有項目は該当なし）。

### E. 次の確認

該当なし（LLMモデルおよび推論ランタイムの対象外）。

### 出典

- [https://arxiv.org/abs/2612.29724v1](https://arxiv.org/abs/2612.29724v1) · 確認 2026-12-21T13:12:22+09:00 — arXivアブストラクトページを取得し、著者・公開日（2026/12/17）・Zero-LLMグラフフレームワークの概要とベンチマーク数値を照合した。

## 🆕 NEW · integration: check VRAM before preloading vision text and OCR models

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\] ollama/ollamaのオープン中PR #20726。8 GiB VRAMバジェット環境でvision-textとvision-ocr-documentがQwen 3.6 27BやNemotron 3 33BをGPU常駐チェック前にプリロードしようとしていた問題に対し、モデル利用可能後・プリロード前にモデルサイズチェックを適用する統合テストの修正（[出典](https://github.com/ollama/ollama/pull/20726)、2026-12-21T13:12:22+09:00確認）。未マージ、収録リリースなし。

**判定理由：** \[事実\] 統合テスト（integration）のプリロード適格性チェック修正であり、未マージかつローカルテストのみ（[出典](https://github.com/ollama/ollama/pull/20726)）。\[推論\] ランタイム本体の機能・性能変更ではなく、マージおよび実機検証前のため保留と判定。

**評価環境：** ローカルのループバックテスト環境（Local tests only. No hardware rerun.）。

### B. 性能報告と再現状況

- \[事実\] 投稿者主張: go test -tags "integration release" ./integration -run "^TestVisionPreloadEligibility$" -count=1（-race有無両方）を通過し、一時的なGoオーバーレイでHTTP 500失敗パス等を確認（[出典](https://github.com/ollama/ollama/pull/20726)）。
- \[事実\] 独立再現: 未確認（ローカルテストのみ、実機ハードウェアでの再実行なしと明記）。

### C. 負の情報

- 実機ハードウェアでの再実行は行われていない。オープン中のPRであり未マージ。

### D. 未確認事項

- 実機ハードウェアでの動作結果、マージ可否、収録リリース、独立再現の有無は未確認。

### E. 次の確認

PRのマージおよび実機ハードウェアでの統合テスト結果の出現を待つ。

### 出典

- [https://github.com/ollama/ollama/pull/20726](https://github.com/ollama/ollama/pull/20726) · 確認 2026-12-21T13:12:22+09:00 — GitHub PR #20726を取得し、open状態、修正内容、ローカルテスト結果を照合した。

## 🆕 NEW · server: reuse resolved manifests when listing models

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] ollama/ollamaのオープン中PR #20732。/api/tagsや/v1/modelsでのモデル一覧取得時に名前付きマニフェストを再読み込み・再パースしていた処理を改善し、列挙時に解決済みのマニフェストを再利用して並行retagによるメタデータ混在も防止する（[出典](https://github.com/ollama/ollama/pull/20732)、2026-12-21T13:12:22+09:00確認）。未マージ、収録リリースなし。

**判定理由：** \[事実\] モデル一覧APIのレイテンシとメモリ割り当てを約3分の1に削減し、並行retag時の整合性も改善する最適化である（[出典](https://github.com/ollama/ollama/pull/20732)）。\[推論\] 実用的なランタイム性能・安定性改善であるため、マージ動向を含め要検討と判定。

**評価環境：** Apple M5 Max上のローカル環境（5回実行の中央値）、go testおよびBenchmarkListModels。

### B. 性能報告と再現状況

- \[事実\] 投稿者測定: Apple M5 Max上でのローカル5回実行の中央値で、25 copied tensor manifests（26,232 layers）の時間が132.83 → 48.61 ms、割り当てが75.81 → 25.95 MBに、32 synthetic manifests（各733 layers）の時間が123.61 → 42.39 ms、割り当てが64.07 → 21.48 MBに改善（[出典](https://github.com/ollama/ollama/pull/20732)）。
- \[事実\] 独立再現: 未確認。

### C. 負の情報

- オープン中のPRであり未マージ。独立再現なし。

### D. 未確認事項

- マージ可否、収録リリース、他OS・他ストレージ環境での再現性は未確認。

### E. 次の確認

PRのレビュー・マージ状況と収録リリースを確認し、必要に応じて多数のモデルを保持する環境で一覧取得性能を検証する。

### 出典

- [https://github.com/ollama/ollama/pull/20732](https://github.com/ollama/ollama/pull/20732) · 確認 2026-12-21T13:12:22+09:00 — GitHub PR #20732を取得し、open状態、マニフェスト再利用の変更内容、Apple M5 Maxでの測定値を照合した。

## 🆕 NEW · \[MM\]\[CG\] Support ViT full CUDA graph for BAGEL

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] vllm-project/vllmのオープン中PR #76042。ByteDance-Seed/BAGEL-7B-MoT向けに--compilation-config '{"cudagraph_mm_encoder":true}'によるオプトインのViTフルCUDAグラフキャプチャを追加（[出典](https://github.com/vllm-project/vllm/pull/76042)、2026-12-21T13:12:22+09:00確認）。未マージ、収録リリースなし。

**判定理由：** \[事実\] マルチモーダルモデルBAGEL-7B-MoTのViTエンコーダ向けCUDAグラフ対応でディスパッチオーバーヘッド削減が報告されているが、投稿者測定は1層ダミータワーの合成入力のみでフルチェックポイントでの検証が未実施（[出典](https://github.com/vllm-project/vllm/pull/76042)）。\[推論\] 実運用モデルでの効果と精度を確認するため要実測と判定。

**評価環境：** Colab Tesla T4（15 GiB）、Python 3.13.18、FP16、1層ダミータワー、32x32合成入力。

### B. 性能報告と再現状況

- \[事実\] 投稿者測定: Colab Tesla T4（15 GiB, Python 3.13.18, FP16, vLLM nightly 0.36.0rc1.dev462+gb7ea27e98）上の1層ダミータワー・32x32合成入力マイクロベンチマークで、batch 1がeager 1.0953–1.2033 ms → graph 0.1605–0.1638 ms、batch 2がeager 1.1046–1.2114 ms → graph 0.1713–0.1859 ms。pytest 2 passed（[出典](https://github.com/vllm-project/vllm/pull/76042)）。
- \[事実\] 独立再現: 未確認。

### C. 負の情報

- T4（15 GiB）では非量子化のフルチェックポイントを保持できないため、フルチェックポイントでの精度、ピークメモリ、サービングTTFTは未検証。オープン中のPRであり未マージ。

### D. 未確認事項

- フルチェックポイントでの精度、ピークメモリ、サービングTTFT、マージ可否、独立再現の有無は未確認。

### E. 次の確認

十分なVRAMを持つGPU環境でByteDance-Seed/BAGEL-7B-MoTのフルチェックポイントを用いた精度・ピークメモリ・サービングTTFTを実測する。

### 出典

- [https://github.com/vllm-project/vllm/pull/76042](https://github.com/vllm-project/vllm/pull/76042) · 確認 2026-12-21T13:12:22+09:00 — GitHub PR #76042を取得し、open状態、BAGEL向けCUDAグラフ対応、T4での合成入力マイクロベンチマークおよび制約事項を照合した。

## 🆕 NEW · \[Model\]\[Perf\]\[Hardware\]\[NVIDIA\] Ergo: SM90a (H200) specialized decode kernels and TP8/EP8 fast paths

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] vllm-project/vllmのオープン中ドラフトPR #76057。8x H200（SM90）上のAmazon-FMR/Ergo（1.1T total / 55B active MoE）向けに、SM90a特化デコードカーネル（wgmma split-KV等）、純粋TP8コレクティブ、MoE最適化、MXFP4サポートを追加する（[出典](https://github.com/vllm-project/vllm/pull/76057)、2026-12-21T13:12:22+09:00確認）。未マージ、収録リリースなし。

**判定理由：** \[事実\] H200環境での大規模MoE（Amazon-FMR/Ergo）のデコードスループットとレイテンシを大幅に改善する最適化だが、現時点ではドラフトPRで設定面の課題が残る（[出典](https://github.com/vllm-project/vllm/pull/76057)）。\[推論\] 性能改善幅が大きいため継続監視・検討の価値があり要検討と判定。

**評価環境：** 8x H200 SXMノード（SM90）、AgentXエージェントコーディングトレースリプレイ（3600s、max_model_len=1048576、BF16 Q / FP8 KV global + BF16 KV sliding-window）。

### B. 性能報告と再現状況

- \[事実\] 投稿者測定: 8x H200 SXMノード・AgentXトレースリプレイ（3600s, max_model_len=1048576）で、stock DP2xTP4 Marlin BF16-KV比でConc 1が1,566 → 2,965 tok/s/GPU（1.89x）、Conc 16が4,870 → 11,628 tok/s/GPU（2.39x）、Conc 32が1,652 → 20,323 tok/s/GPU（12.3x）。精度（seed=42）はGSM8K 92/100 → 92/100、GPQA Diamond 172/198 → 172/198、MRCR 0.4283 → 0.4420（[出典](https://github.com/vllm-project/vllm/pull/76057)）。
- \[事実\] 独立再現: InferenceX CI（SemiAnalysisAI/InferenceX#5850）での実行に言及があるが、独立した第三者再現としては未確認。

### C. 負の情報

- ドラフトPRでありマージ準備未了（It is not ready to merge）。約40個のERGO_*環境変数スイッチが散在しておりadditional_configへの整理が未完了。独立再現未確認。

### D. 未確認事項

- マージ可否、収録リリース、他環境での再現性、独立した第三者再現の有無は未確認。

### E. 次の確認

環境変数スイッチのadditional_config統合やレビューの進展、マージ状況を追跡する。

### 出典

- [https://github.com/vllm-project/vllm/pull/76057](https://github.com/vllm-project/vllm/pull/76057) · 確認 2026-12-21T13:12:22+09:00 — GitHub PR #76057を取得し、open状態、SM90a特化カーネル・TP8/EP8最適化の内容、8x H200での測定値、Known gapsを照合した。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
