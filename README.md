# LLM Watch

**LLMモデルと推論ランタイムの更新・検証レポート**

軽量モデルと推論ランタイムの新着情報を定期的に自動収集  
「何がリリースされたか」「何が改善されたか」「検証するべきか」をREADMEにまとめてレポート化する

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST）     | 根拠確認（JST）           | 入力の検知（JST）         |
| ------------------- | ------------------------- | ------------------------- |
| 2026-12-03 16:02:39 | 2026-12-03T15:30:30+09:00 | 2026-12-03T15:27:28+09:00 |

検証完了 17件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :----: | :----: | :--: | :----: |
|  7件   |  10件  | 0件  |  0件   |

公開リリース・開発中の提案・研究報告の17件を検証。要検討7件、要実測10件。性能値は投稿者の報告で、独立した再現と利用環境での効果は未確認。

| 新着                                                                                                                                                                                        | 更新内容                                                                                               | 判定      | 評価環境                                                                                                                        |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | --------- | ------------------------------------------------------------------------------------------------------------------------------- |
| 🆕 NEW [b12949: jinja: use bitmask for input marking (#33553)](https://github.com/ggml-org/llama.cpp/releases/tag/b12949)                                                                   | \[事実\] b12949はJinjaの入力マーキングをbitmask化する変更を収録する。                                  | 🟢 要検討 | \[事実\] 対象はJinja入力処理で、特定ハードウェアの性能報告ではない。                                                            |
| 🆕 NEW [b12940](https://github.com/ggml-org/llama.cpp/releases/tag/b12940)                                                                                                                  | \[事実\] b12940はMetal・Vulkanの演算変更を含むcommit 89a6a47を指す。                                   | 🟢 要検討 | \[事実\] 対象はMetalのELU・EXPM1・XIELUとVulkanのELUである。                                                                    |
| 🆕 NEW [b12939](https://github.com/ggml-org/llama.cpp/releases/tag/b12939)                                                                                                                  | \[事実\] b12939のリリース本文はmistral-large4のRoPEテストがランダムに失敗する問題の修正を示す。        | 🟢 要検討 | \[事実\] 対象はmistral-large4のRoPEテストである。                                                                               |
| 🆕 NEW [b12938](https://github.com/ggml-org/llama.cpp/releases/tag/b12938)                                                                                                                  | \[事実\] b12938はAmazon-FMR/Ergo対応を収録する。                                                       | 🔵 要実測 | \[事実\] 投稿者の条件はrtx-pro-6000x8、全層GPU配置、カード間layer split、未調整である。                                         |
| 🆕 NEW [TreeFlash Support](https://github.com/ggml-org/llama.cpp/pull/33583)                                                                                                                | \[事実\] TreeFlashによる木構造の投機デコードと検証を追加するDraft PRである。                           | 🟢 要検討 | \[事実\] 投稿者の記載範囲はCPU・CUDA実装、互換Nemotron-H hybrid target、単一server slotである。                                 |
| 🆕 NEW [openvino: CI fixes, add Q2_0 support, improve NPU support](https://github.com/ggml-org/llama.cpp/pull/33579)                                                                        | \[事実\] OpenVINOのELUテスト修正、Q2_0重み対応、GPUモデル対応、NPU対応改善を提案する未マージPRである。 | 🔵 要実測 | \[事実\] 対象はOpenVINO GPU・NPUで、NPU static graphではRoPE cos/sinをhost上のf32で計算する。                                   |
| 🆕 NEW [\[MM\] Support encoder CUDA graph for DiffusionGemma](https://github.com/vllm-project/vllm/pull/71484)                                                                              | \[事実\] DiffusionGemmaのvision encoderへCUDA graphを追加するDraft PRである。                          | 🔵 要実測 | \[事実\] 投稿者の条件は「87d2ad0e7e with this change, 1x H200」である。                                                         |
| 🆕 NEW [\[Model\] Add native StartLux decisions with images, video, and wide choices](https://github.com/vllm-project/vllm/pull/71479)                                                      | \[事実\] StartLuxの画像・動画・多数選択肢を含むnative decisions対応を追加する未マージPRである。        | 🔵 要実測 | \[事実\] 投稿者はNVIDIA B300、StartLux-Decision-v1.1-0.8B-Instant、checkpoint「6496ae64」で検証したと報告する。                 |
| 🆕 NEW [\[MoE\] Fuse tanh-GELU/SiLU activation with per-token FP8 quantize in the FP8 experts (1.03x)](https://github.com/vllm-project/vllm/pull/71472)                                     | \[事実\] FP8 expertsで活性化とper-token FP8量子化を融合する未マージPRである。                          | 🔵 要実測 | \[事実\] 投稿者はDiffusionGemma-26B-A4B-it-FP8-dynamic、one H200、TP=1、512 SPEED-Bench 2k low-entropy prompts、…               |
| 🆕 NEW [\[RL\]\[Model Loader\] Direct reload of online quantization by default](https://github.com/vllm-project/vllm/pull/71471)                                                            | \[事実\] 対応するonline quantization構成をautoモードでdirect reloadへ振り分ける未マージPRである。      | 🔵 要実測 | \[事実\] 対象はVLLM_RELOAD_MODE=autoと--weight-transfer-configを使う対応online quantization構成で、EPLB等の除外条件がある。     |
| 🆕 NEW [\[Bugfix\]\[Model\] GLM-5-Next: implement compute_logits_local for batch-sharded sampling](https://github.com/vllm-project/vllm/pull/71468)                                         | \[事実\] GLM-5-Nextの両entry pointにcompute_logits_localを追加する未マージPRである。                   | 🔵 要実測 | \[事実\] 対象はGLM-5-NextのGPU sampling経路と--enable-batch-sharded-samplingである。                                            |
| 🆕 NEW [\[Bugfix\]\[Kernel\] Prevent int32 overflow in per_token_group_quant_8bit_kernel](https://github.com/vllm-project/vllm/pull/71463)                                                  | \[事実\] per-token group量子化カーネルのindex計算を拡幅し、整数overflowを防ぐ未マージPRである。        | 🔵 要実測 | \[事実\] 対象はcsrc/quantization/w8a8/fp8/per_token_group_quant.cuのCUDA実装である。                                            |
| 🆕 NEW [app/ui: do not send model search queries upstream when cloud is disabled](https://github.com/ollama/ollama/pull/20115)                                                              | \[事実\] cloud無効時のModelPickerによるupstream問い合わせを抑制する未マージPRである。                  | 🔵 要実測 | \[事実\] 対象はdesktop ModelPicker、OLLAMA_NO_CLOUD=1、およびcloud状態の読込前であり、推論バックエンド固有の変更ではない。      |
| 🆕 NEW [server: keep models with unreadable configs in the list](https://github.com/ollama/ollama/pull/20113)                                                                               | \[事実\] configが読めないローカルモデルも一覧に残す未マージPRである。                                  | 🔵 要実測 | \[事実\] 対象はmanifestが読める一方、config blobが欠落・不正な状態でのserverとollama listである。                               |
| 🆕 NEW [Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning](http://arxiv.org/abs/2612.04106v1)             | \[事実\] Qwen3-4Bを基盤に、人材マッチングの複数タスクをSFTとGSPOで後学習する論文である。               | 🟢 要検討 | \[事実\] 著者のserving評価はQwen3-4BへのLoRA、vLLM、single NVIDIA L40、no-CoT、各タスク1,000 requests、最大concurrency 8の飽和… |
| 🆕 NEW [Counter with peace! Persona-guided Discrete Stochastic Processes for Conditioned Counterspeech Generation](http://arxiv.org/abs/2612.03629v1)                                       | \[事実\] persona条件付きcounterspeech向けの離散拡散方式PULSEとPeaceCONANを提案する論文である。         | 🟢 要検討 | \[事実\] 論文は4-bit quantization、LoRA r=16・alpha=32、NVIDIA A100の80 GBでの学習、72%/8%/20% splitとseed 42を記載する。       |
| 🆕 NEW [Benchmarking Small Language Models for Legal Retrieval-Augmented Generation: Structural Validity, Citation Compliance, and Inference Efficiency](http://arxiv.org/abs/2612.01130v2) | \[事実\] llama.cppを使うローカル法律RAGで、小型モデルの構造遵守・引用・推論効率を比較する論文である。  | 🟢 要検討 | \[事実\] 著者の環境はi7-1360P、GPU「Not Used」、RAM「15.69 GB detected (16 GB approx.)」、Windows 10 Home、llama-cpp-p…         |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](reports/judgments/2026-12-03T152925+0900-64434d1a/README.md)**

- **b12949: jinja: use bitmask for input marking (#33553)：** 未確認 — \[事実\] 未確認：性能値、独立再現、利用者実測、後続PRの収録状況、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。
- **b12940：** 未確認 — \[事実\] 未確認：具体的な評価GPU、モデル品質への影響、性能値、独立再現、利用者実測、PRのマージ日時、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。／\[事実\] 再取得で撤回を要する記述は該当なし。
- **b12939：** 未確認 — \[事実\] 未確認：詳細な失敗条件、対象ハードウェア、PRのマージ詳細、性能値、独立再現、利用者実測、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（テスト変更）。
- **b12938：** 未確認 — \[事実\] 未確認：重みファイルの公開実態、LICENSE名・原文・商用利用可否、活性パラメータ数、量子化ファイル一覧、他ランタイム対応、独立再現、利用者実測。／\[事実\] 投稿者によるPyTorchとの部分モデルlogits照合は、独立した性能再現には数えない。
- **TreeFlash Support：** 未確認 — \[事実\] 未確認：収録リリース、定量的速度・メモリ・品質、独立再現、利用者実測、対応重みの公開実態。／\[事実\] ランタイム候補としてモデル固有項目は該当なし、関連モデルのLICENSE・商用利用可否・パラメータ数・量子化版は未確認。
- **openvino: CI fixes, add Q2_0 support, improve NPU support：** 未確認 — \[事実\] 未確認：収録リリース、GPU・NPU機種、性能・品質の定量値、独立再現、利用者実測、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版公開は該当なし（ランタイム候補）。
- **\[MM\] Support encoder CUDA graph for DiffusionGemma：** 未確認 — \[事実\] 未確認：収録リリース、画像サイズ・batch条件の全詳細、end-to-end速度、独立再現、利用者実測、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。
- **\[Model\] Add native StartLux decisions with images, video, and wide choices：** 未確認 — \[事実\] 未確認：収録リリース、実運用の品質・速度・メモリ、第三者再現、利用者実測、LICENSE原文と商用利用条件。／\[事実\] ランタイム候補のモデル固有項目は該当なし、関連checkpointの重み公開・実パラメータ数・量子化版は未確認。
- **\[MoE\] Fuse tanh-GELU/SiLU activation with per-token FP8 quantize in the FP8 experts (1.03x)：** 未確認 — \[事実\] 未確認：収録リリース、独立した性能再現、利用者実測、他GPUでの効果、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版公開は該当なし（ランタイム候補）。
- **\[RL\]\[Model Loader\] Direct reload of online quantization by default：** 未確認 — \[事実\] 未確認：収録リリース、測定ハードウェア、更新時間・メモリの数値、独立再現、利用者実測、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。
- **\[Bugfix\]\[Model\] GLM-5-Next: implement compute_logits_local for batch-sharded sampling：** 未確認 — \[事実\] 未確認：収録リリース、実測GPU・TP条件、速度効果、独立再現、利用者実測、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（ランタイム変更）。
- **\[Bugfix\]\[Kernel\] Prevent int32 overflow in per_token_group_quant_8bit_kernel：** 未確認 — \[事実\] 未確認：収録リリース、実機再現条件、影響モデル、速度への影響、独立再現、利用者実測、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版は該当なし（カーネル変更）。
- **app/ui: do not send model search queries upstream when cloud is disabled：** 未確認 — \[事実\] 未確認：収録リリース、独立した通信挙動の再現、利用者実測、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版、性能ベンチマークは該当なし（UI通信制御）。
- **server: keep models with unreadable configs in the list：** 未確認 — \[事実\] 未確認：収録リリース、独立再現、利用者実測、LICENSE原文と商用利用条件。／\[事実\] モデル固有の重み・パラメータ数・量子化版、性能ベンチマークは該当なし（モデル一覧処理）。
- **Multi-Task Post-Training of Small Language Models for Industrial Job-Person Matching: From SFT Cold-Start to Reinforcement Learning：** 未確認 — \[事実\] 未確認：後学習重み・LoRAの公開URL、LICENSE名と原文に基づく商用利用可否、正確な総数・活性パラメータ数、量子化版、ランタイムの対応リリース。／\[事実\] 独立再現と利用者実測は未確認であり、著者の測定を第三者再現に数えない。
- **Counter with peace! Persona-guided Discrete Stochastic Processes for Conditioned Counterspeech Generation：** 未確認 — \[事実\] 未確認：重み公開URL、モデルLICENSE名・原文・商用利用可否、総数・活性パラメータ数、配布量子化版、主要ランタイム対応とリリース。／\[事実\] 未確認：独立再現、利用者実測、推論速度・メモリ。／\[事実\] 論文中の4-bit実験設定は、量子化重みの公開を確認する根拠にはならない。
- **Benchmarking Small Language Models for Legal Retrieval-Augmented Generation: Structural Validity, Citation Compliance, and Inference Efficiency：** 未確認 — \[事実\] 未確認：評価重みの正確な公開URL・revision、各LICENSE原文と商用利用可否、全モデルの正確なパラメータ数・量子化仕様、ランタイム対応のIssue・リリース。／\[事実\] 未確認：論文結果の独立再現、利用者実測、異なる出力予算での感度。／\[事実\] 新規モデルの重み公開は該当なし（既存モデルの比較論文…

<!-- verification-summary:end -->

[最新の検証・検証履歴](reports/README.md) · [構築・運用ドキュメント](LLM動向%20監視環境%20構築ドキュメント.md)

## 検知と検証の流れ

| 工程         | 処理                                      | 実行方法                                        |
| ------------ | ----------------------------------------- | ----------------------------------------------- |
| 検知         | GitHub・Hugging Face・arXivから新着を取得 | `detect.py`をタスクスケジューラまたはcronで起動 |
| 検証・判断   | 一次ソース、対応環境、評価条件を確認      | Codexで検知より低い頻度で実行。現在は手動運用   |
| レポート更新 | 最新サマリーと詳細レポートを保存          | 判断ジョブごとに更新し、過去の結果を履歴に保存  |

検知層で収集した情報をカテゴリ分け

- 更新内容：新モデル、機能追加、不具合修正など
- 対応条件：CPU・GPU、ランタイム、必要なメモリなど
- 根拠の確度：公式発表、投稿者の測定、第三者の再現を区別
- 判定：要検討／要実測／保留／対象外と、その理由
- 注意点・次の確認：不具合、ライセンス、未確認事項、比較すべき条件

対象はCPU・GPU・各種アクセラレータ上のLLMモデルと推論ランタイム。テキスト・音声などの用途を含みます。

## 手動実行

Codex CLIをインストール・認証した環境で実行します。

```bash
./run.sh                       # 新着を収集
./run_judge.sh --prepare-only   # 未検証候補を確認（Codexは起動しない）
./run_judge.sh                  # 検証・レポート生成・README反映
```

未検証候補がない場合はCodexを起動しません。候補は1回に最大20件処理し、残りは次回に処理します。`--limit 5`で件数を指定できます。失敗した候補は次回の対象に残ります。

`CODEX_BIN`でCodexの実行ファイルを指定できます。実行ログは`logs/`、検知済み状態と検証済み状態は`state/`に保存します。これらと認証情報はGit管理から除外します。cron登録とGitHubへの自動pushは行いません。

## ファイル構成

| ファイル                      | 役割                                       | 判断ジョブによる更新 |
| ----------------------------- | ------------------------------------------ | -------------------- |
| `README.md`                   | プログラムの目的・構成・運用の説明         | 自動更新欄のみ転記   |
| `run_judge.sh` / `judge.py`   | 判断ジョブの起動・未検証管理・出力チェック | 更新しない           |
| `prompts/judge.txt`           | 判断層の検証・出力ルール                   | 更新しない           |
| `reports/README.md`           | 最新の検証サマリーと検証履歴               | 更新する             |
| `reports/judgments/<実行ID>/` | 各回の詳細レポート・入力・実行記録         | 実行ごとに新規作成   |
| `reports/latest.md`           | 最新の検知結果                             | 検知層が更新         |
| `reports/items.jsonl`         | 検知した新着の蓄積                         | 検知層が追記         |

## レポートの読み方

[検証レポート](reports/README.md)に更新日時・新着・判定・根拠を掲載します。短い結果はサマリーに全文、長い結果は詳細レポートに掲載します。

**🆕 NEW** は各レポートで初めて取り上げた項目。公開直後という意味ではなく、過去のレポートではその回の新着を示します。

判定は「要検討／要実測／保留／対象外」。公開の確認、投稿者の性能報告、独立した再現、利用者の実測を区別します。

## 運用と編集

判断層は現在、手動運用です。判断ジョブは検証レポートを作成し、`python3 update_readme.py`で最新サマリーをこのREADMEの自動更新欄へ転記します。タイトル・概要・説明文は保持します。自動更新欄以外の編集は開発作業として行います。

過去の実行フォルダは保存し、再検証では新しい実行フォルダを作成します。検証不能の場合は失敗状況を記録し、直近の成功した検証へのリンクを残します。

- [判断用プロンプト](prompts/judge.txt)
- [最新の検知結果](reports/latest.md)
- [構築・運用ドキュメント](LLM動向%20監視環境%20構築ドキュメント.md)

## ブックマーク
https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf
