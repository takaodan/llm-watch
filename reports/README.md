# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-21 13:12:39 | 2026-12-21T13:12:22+09:00 | 2026-12-21T12:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 2件 | 1件 | 1件 | 1件 |

5件の候補を一次ソースで検証し、vLLMのErgo SM90a最適化PRとOllamaのモデル一覧最適化PRを要検討、vLLMのBAGEL向けViT CUDAグラフPRを要実測、Ollamaの統合テスト修正PRを保留、Zero-LLMのarXiv論文を対象外と判定した。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [Zero-LLM Cross-Lingual Graph-Constrained MCP Dispatch: Non-Bijective Statutory Chaining, Split-Conformal Abstention, and the Linear-Readout Expressivity Dichotomy](http://arxiv.org/abs/2612.29724v1) | \[事実\] 22のインド公用語を対象とした型付きMCPツールへのクエリルーティングおよび法定条文の非全単射連鎖・判例検索向けに、組み込みRustプロパティグラフフレームワーク（JanSetu-Graph on Samyama-Graph）を用いたZero-LLMの5モード・スキーマ… | 🔴 対象外 | 24言語、589件の最高裁判決、31個のバイオメディカルツール、11グラフ（2.85Mノード、5.80Mエッジ）上の821ライブDBクエリ（論文アブストラクト記載、ハードウェア詳細はアブストラクトに記… |
| 🆕 NEW [integration: check VRAM before preloading vision text and OCR models](https://github.com/ollama/ollama/pull/20726) | \[事実\] ollama/ollamaのオープン中PR #20726。8 GiB VRAMバジェット環境でvision-textとvision-ocr-documentがQwen 3.6 27BやNemotron 3 33BをGPU常駐チェック前にプリロードしようとしていた問題に対… | 🟡 保留 | ローカルのループバックテスト環境（Local tests only. No hardware rerun.）。 |
| 🆕 NEW [server: reuse resolved manifests when listing models](https://github.com/ollama/ollama/pull/20732) | \[事実\] ollama/ollamaのオープン中PR #20732。/api/tagsや/v1/modelsでのモデル一覧取得時に名前付きマニフェストを再読み込み・再パースしていた処理を改善し、列挙時に解決済みのマニフェストを再利用して並行retagによるメタデータ混在も防止する… | 🔵 要検討 | Apple M5 Max上のローカル環境（5回実行の中央値）、go testおよびBenchmarkListModels。 |
| 🆕 NEW [\[MM\]\[CG\] Support ViT full CUDA graph for BAGEL](https://github.com/vllm-project/vllm/pull/76042) | \[事実\] vllm-project/vllmのオープン中PR #76042。ByteDance-Seed/BAGEL-7B-MoT向けに--compilation-config '{"cudagraph_mm_encoder":true}'によるオプトインのViTフルCUDAグラ… | 🟢 要実測 | Colab Tesla T4（15 GiB）、Python 3.13.18、FP16、1層ダミータワー、32x32合成入力。 |
| 🆕 NEW [\[Model\]\[Perf\]\[Hardware\]\[NVIDIA\] Ergo: SM90a (H200) specialized decode kernels and TP8/EP8 fast paths](https://github.com/vllm-project/vllm/pull/76057) | \[事実\] vllm-project/vllmのオープン中ドラフトPR #76057。8x H200（SM90）上のAmazon-FMR/Ergo（1.1T total / 55B active MoE）向けに、SM90a特化デコードカーネル（wgmma split-KV等）、純粋… | 🔵 要検討 | 8x H200 SXMノード（SM90）、AgentXエージェントコーディングトレースリプレイ（3600s、max_model_len=1048576、BF16 Q / FP8 KV global +… |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-21T131133+0900-304f7f34/README.md)**

- **Zero-LLM Cross-Lingual Graph-Constrained MCP Dispatch: Non-Bijective Statutory Chaining, Split-Conformal Abstention, and the Linear-Readout Expressivity Dichotomy：** 未確認 — 重みの公開有無、ライセンス、パラメータ数、量子化版有無、主要ランタイム対応状況、独立再現の有無は論文アブストラクトからは未確認（Zero-LLMフレームワークのためモデル固有項目は該当なし）。
- **integration: check VRAM before preloading vision text and OCR models：** 未確認 — 実機ハードウェアでの動作結果、マージ可否、収録リリース、独立再現の有無は未確認。
- **server: reuse resolved manifests when listing models：** 未確認 — マージ可否、収録リリース、他OS・他ストレージ環境での再現性は未確認。
- **\[MM\]\[CG\] Support ViT full CUDA graph for BAGEL：** 未確認 — フルチェックポイントでの精度、ピークメモリ、サービングTTFT、マージ可否、独立再現の有無は未確認。
- **\[Model\]\[Perf\]\[Hardware\]\[NVIDIA\] Ergo: SM90a (H200) specialized decode kernels and TP8/EP8 fast paths：** 未確認 — マージ可否、収録リリース、他環境での再現性、独立した第三者再現の有無は未確認。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
