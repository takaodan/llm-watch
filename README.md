# LLM Watch

**LLMと推論ランタイムの更新情報を自動で収集・検証し、レポートを作成するPythonパイプライン**

- **収集対象**：推論ランタイムのリリース・PR（GitHub: llama.cpp / vLLM / Ollama）、主要組織の新着モデル（Hugging Face）、小型LLM・量子化論文（arXiv）
- **検証方法と判定基準**：一次ソース（公式リポジトリ・論文・LICENSE原文）のみを照合し、公式発表・投稿者の測定・第三者による再現を区別。品質・速度・メモリ・新機能・不具合修正の観点と根拠の確かさから、**要検討**（追加検討の価値あり）／**要実測**（性能・動作の確認が必要）／**保留**（情報不足・取得失敗）／**対象外** に分類し、評価環境・不具合・制約・注意点・未確認事項を記録

検証CLI（`agy` / Gemini CLI / Codex CLI、差し替え可能）で日次実行し、履歴付きMarkdownレポートを [reports ブランチ](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md) に公開します。

※ 監視対象（`config.json`）や検証・分類基準（`prompts/judge.txt`）は、導入後に用途へ合わせてカスタマイズできます。

## 自動検証レポート（最新から3件）

直近の検証回から、検知日時が新しい順に3件を表示します。同時に検知した場合は発生日時が新しい順に並べます。3件未満の場合は全件を表示します。

<!-- verification-sample:start -->

<p align="right">Updated 2026-12-27 10:31:11（JST）</p>

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Rust Frontend\]\[Multimodal\] Support image and video inputs for Muse Glimmer](https://github.com/vllm-project/vllm/pull/78132) | \[事実\] vLLMのRustフロントエンド（vllm-chat）に、Muse Glimmer（model_type: "muse_glimmer"、1.0および1.5系）の画像・動画入力を扱うMuseGlimmerSpecとMuseGlimmerVisionProcessorを追… | 🔵 要検討 | \[事実\] 投稿者ローカル検証: macOS Apple Silicon、cargo 1.95.0、commit a76c27b868beb17699e9edc48d859b23288ffe11。car… |
| New [\[Bugfix\]\[MoE\]\[LoRA\] Stash unquantized hidden states during Triton MoE warmup](https://github.com/vllm-project/vllm/pull/78129) | \[事実\] FP8 MoEモデルを--enable-lora付きで起動した際、Triton MoEウォームアップ（vllm/model_executor/warmup/triton_moe_warmup.py）がFP8量子化済みhidden_statesをそのまま渡し、_fused… | 🟢 要実測 | \[事実\] 投稿者ローカル検証: CPUユニットテスト（commit 10b5f6aeeabc21d24e16ef847b2adfa890b24a83）。pytest tests/model_execu… |
| New [b13723](https://github.com/ggml-org/llama.cpp/releases/tag/b13723) | \[事実\] llama.cppプレリリースb13723。VulkanバックエンドのGATED_DELTA_NETシェーダーで、トークンごとの2回のsubgroup reductionをvec3の1回に統合する変更（#35618）を含む。NVIDIAコンパイラの性能問題も回避すると記… | 🟢 要実測 | \[事実\] Vulkanバックエンド。リリースノート記載の測定環境はRTX 5090およびRTX 4070（KDA prefill op time、Kimi-Linear-48B-A3B IQ1_M、Q… |

<!-- verification-sample:end -->

[最新の検証結果と履歴](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md)

| 項目 | 内容 |
| --- | --- |
| 主な技術 | Python 3、Bash、GitHub API、Hugging Face、arXiv、Antigravity CLI（`agy`）／Gemini CLI／Codex CLI |
| 情報の管理 | JSONLの候補データ、処理状態、実行ログ、実行単位のレポート |
| 検証の観点 | 公式情報・投稿者の測定・第三者による再現を区別し、環境や未確認事項を記録 |
| 運用 | 検知は6時間ごとにcron実行。検証（`agy`・最大5件）と検証レポートのGitHubへの公開は毎日10:30にcron実行。バックエンドの変更・手動実行にも対応 |

## システム構成

| 工程 | 処理 | 主なファイル |
| --- | --- | --- |
| 1. 検知 | GitHub、Hugging Face、arXivから新着候補を取得し、重複を避けて蓄積 | `detect.py`、`run.sh` |
| 2. 検証 | 未検証候補をバッチ処理し、根拠・環境・判定を構造化して記録（バックエンド差し替え対応） | `judge.py`、`run_judge.sh`、`run_judge_cron.sh`、`prompts/judge.txt` |
| 3. レポート | 実行ごとの詳細を保存し、日次検証のサマリーと履歴を reports ブランチへ公開 | `reports/`、`update_readme.py` |

検証結果は「要検討／要実測／保留／対象外」で整理します。「要検討」は採用や性能優位の確定を意味しません。判定の根拠、対応環境、未確認事項は各レポートに記録します。

判定表示: 🔵 要検討 · 🟢 要実測 · 🟡 保留 · 🔴 対象外

## セットアップ

### 前提環境

- Python 3（テスト環境は3.12.3）
- Linux、macOS、またはWSL2などのBash環境
- 検証を実行する場合は利用するCLI（Antigravity CLI `agy`／Gemini CLI／Codex CLI）のインストールと認証
- Pythonの外部パッケージ依存はありません。標準ライブラリを使用します。
- GitHub APIの利用上限を緩和したい場合は、任意で`GITHUB_TOKEN`を設定します。

### 取得と初期設定

```bash
git clone https://github.com/takaodan/llm-watch.git
cd llm-watch

# 任意: GitHub API用トークンを設定（トークンなしでも実行可能）
export GITHUB_TOKEN="<GitHub token>"

# 利用する検証CLIがPATHにない場合のみ設定（agyは ~/.gemini/bin/agy も自動検出）
export AGY_BIN="/path/to/agy"
export GEMINI_BIN="/path/to/gemini"
export CODEX_BIN="/path/to/codex"
```

検知スクリプトは`GITHUB_TOKEN`を環境変数から読み込みます。継続運用ではトークンをスクリプトやGit管理対象ファイルに直接書かず、適切な権限の環境ファイルなどから読み込んでください。既定の検証バックエンドは`config.json`の`judge_backend`（現在`agy`）で設定でき、`--backend`オプションや環境変数`LLM_WATCH_JUDGE_BACKEND`で差し替え可能です。

## 実行方法

```bash
# 1. 新着情報を収集
./run.sh

# 2. 未検証候補を確認（検証CLIを起動しない）
./run_judge.sh --prepare-only

# 3. 検証し、詳細レポートとREADMEサマリーを更新（既定は config.json の judge_backend）
./run_judge.sh

# バックエンドやモデルを明示して差し替える場合（agy / codex / gemini）
./run_judge.sh --backend agy --limit 10
./run_judge.sh --backend codex --limit 10
./run_judge.sh --backend gemini --model gemini-2.5-pro
```

候補がない場合、検証ジョブは検証CLIを起動しません。1回の処理件数は手動実行の既定で最大20件です。`./run_judge.sh --limit 5`のように上限を指定できます。失敗した候補は未処理として残り、次回に再試行します。

### 日次検証と公開

収集は毎日 JST 0・6・12・18 時、検証は 10:30 にローカル cron で実行します。検証には agy の `gemini-helium-low` を使い、直近24時間の未検証候補を新しい順に最大5件処理します。入力と Chatbot 用の詳細結果はローカルの `reports/`、既読情報は `state/` に保持します。

`scripts/publish_reports.py` は `state/publish.lock` で二重起動を防ぎ、`scripts/git_sync.py` で専用 worktree の `reports` ブランチを同期します。同期できなければ検証前に停止します。検証後はブランチ内の `reports/README.md` と今回の検証成果物6ファイルだけを公開します。main の README は cron で更新しません。

新規クローンでは最初に専用 worktree を作成します。既存の worktree はそのまま使ってください。別の運用環境では cron スクリプトの Git 著者メールを運用者の GitHub noreply アドレスに変更してください。

```bash
git fetch origin reports
git worktree add --track -b reports state/reports-worktree origin/reports
./run_judge_cron.sh --publish-only
```

### 公開の監視と復旧

`logs/judge.log` の各実行末尾にある `exit=` を確認します。日時は UTC です。

| 終了コード | 意味 |
| --- | --- |
| 0 | 正常終了。対象なし、再送のみの場合を含む |
| 1 | 同期、検証、公開などの失敗 |
| 2 | 検証が一部成功し、公開完了 |
| 3 | 検証または公開ロックを別プロセスが保持 |
| 4 | 公開競合。手動復旧まで新規検証・再送を停止 |

Git の fetch と push は各120秒でタイムアウトします。リモートの先行更新による拒否を確認した場合だけ、rebase と再送を1回試みます。認証エラーや通信障害では、その実行内の再送を行いません。次回起動時に `state/pending-report.json` があれば、AI を呼ばず公開だけを再試行します。手動で再送するときは `./run_judge_cron.sh --publish-only` を使用してください。

競合時は次の手順で復旧します。

1. `state/publish-conflict.json` の理由と実行IDを確認します。停止中はこのファイルを残し、未送信データと専用 worktree を保全してください。
2. `git -C state/reports-worktree status` と `git -C state/reports-worktree log --oneline --left-right HEAD...origin/reports` で差分を調べます。リモートの履歴と今回の成果物を残す形で手動で統合し、reports だけに公開します。未コミットの場合は、実行IDに対応する6ファイルと検証履歴の行も確認します。
3. リモートに今回の詳細と履歴があり、専用 worktree がクリーンでリモートと一致することを確認します。cron と重ならない時間に、`state/pending-report.json`、`state/publish-conflict.json` の順に別名で退避します。最後に `./run_judge_cron.sh --publish-only` で同期を確認します。

共通コマンドは `python3 scripts/git_sync.py sync --help` と `python3 scripts/git_sync.py publish --help` で確認できます。既存の `git-sync` と `git-publish` のリンクも利用できます。

## ファイル構成

| パス | 役割 | 更新タイミング |
| --- | --- | --- |
| `config.json` | 監視ソースと既定の検証バックエンド（`judge_backend` / `judge_model`） | 手動編集 |
| `detect.py` / `run.sh` | 外部ソースから候補を収集 | 検知実行時 |
| `judge.py` / `run_judge.sh` | 未検証候補の抽出、検証CLI（`agy`／`gemini`／`codex`）による検証、出力チェック | 検証実行時 |
| `run_judge_cron.sh` | 毎日10:30のcron検証（`agy`・最大5件）とレポート成果物のみの自動commit・push | cron実行時 |
| `prompts/judge.txt` / `schemas/` | 判定基準と出力形式 | 手動編集 |
| `reports/items.jsonl` | 検知した候補データ | 検知時に追記 |
| `reports/latest.md` | 最新の検知結果 | 検知実行時 |
| `reports/README.md` | ローカルの検証サマリーと実行履歴 | 手動検証時 |
| `reports/judgments/<実行ID>/` | 実行単位の詳細レポートと記録 | 検証実行時に新規作成 |
| `update_readme.py` | レポートのサマリー領域をREADMEへ転記 | 検証実行時 |

## 検証レポートの例

以下は保存時点のサマリーです。詳しい根拠や未確認事項は、[検証履歴と詳細レポート](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md)を参照してください。

<!-- verification-summary:start -->

## 最新の検証

| レポート更新日時（JST） | 出典の最終確認日時（JST） | 最新の検知日時（JST） |
| --- | --- | --- |
| 2026-12-27 10:31:11 | 2026-12-27T10:30:14+09:00 | 2026-12-27T06:00:02+09:00 |

検証完了 5件 ／ 検証不能 0件。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 2件 | 3件 | 0件 | 0件 |

対象5件（vLLM PR 2件、llama.cpp リリース 1件・PR 1件、Ollama PR 1件）を一次ソースで検証しました。vLLM #78129（FP8 MoE + LoRA起動クラッシュ修正）、llama.cpp b13723（Vulkan GATED_DELTA_NET最適化）、llama.cpp #35983（GLM-5.4/glm-dsaのDFlashドラフトモデル向け層入力記録）は実環境での動作確認が必要なため「要実測」、vLLM #78132（Muse Glimmerマルチモーダル対応）とOllama #20942（CohereParserのツール呼び出し破棄修正）は未マージの修正・機能追加のため「要検討」と判定しました。いずれも第三者による性能再現は未確認です。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Rust Frontend\]\[Multimodal\] Support image and video inputs for Muse Glimmer](https://github.com/vllm-project/vllm/pull/78132) | \[事実\] vLLMのRustフロントエンド（vllm-chat）に、Muse Glimmer（model_type: "muse_glimmer"、1.0および1.5系）の画像・動画入力を扱うMuseGlimmerSpecとMuseGlimmerVisionProcessorを追… | 🔵 要検討 | \[事実\] 投稿者ローカル検証: macOS Apple Silicon、cargo 1.95.0、commit a76c27b868beb17699e9edc48d859b23288ffe11。car… |
| New [\[Bugfix\]\[MoE\]\[LoRA\] Stash unquantized hidden states during Triton MoE warmup](https://github.com/vllm-project/vllm/pull/78129) | \[事実\] FP8 MoEモデルを--enable-lora付きで起動した際、Triton MoEウォームアップ（vllm/model_executor/warmup/triton_moe_warmup.py）がFP8量子化済みhidden_statesをそのまま渡し、_fused… | 🟢 要実測 | \[事実\] 投稿者ローカル検証: CPUユニットテスト（commit 10b5f6aeeabc21d24e16ef847b2adfa890b24a83）。pytest tests/model_execu… |
| New [b13723](https://github.com/ggml-org/llama.cpp/releases/tag/b13723) | \[事実\] llama.cppプレリリースb13723。VulkanバックエンドのGATED_DELTA_NETシェーダーで、トークンごとの2回のsubgroup reductionをvec3の1回に統合する変更（#35618）を含む。NVIDIAコンパイラの性能問題も回避すると記… | 🟢 要実測 | \[事実\] Vulkanバックエンド。リリースノート記載の測定環境はRTX 5090およびRTX 4070（KDA prefill op time、Kimi-Linear-48B-A3B IQ1_M、Q… |
| New [model/parsers: select earliest block opener in CohereParser](https://github.com/ollama/ollama/pull/20942) | \[事実\] OllamaのCohereParser（model/parsers/cohere.go）で、同一チャンク内に&lt;&#124;START_ACTION&#124;&gt;の後に&lt;&#124;START_TEXT&#124;&gt;または&lt;&#124;START_RESPONSE&#124;&gt;が現れると、先行するツール呼び出しブロックが破棄される… | 🔵 要検討 | \[事実\] 投稿者によるユニットテスト実行（go test -v ./model/parsers -run TestCohere）。OS・ハードウェア・Goバージョンの記載なし。 |
| New [glm-dsa : record layer inputs for DFlash draft models](https://github.com/ggml-org/llama.cpp/pull/35983) | \[事実\] GLM-5.4（glm-loop）およびグラフを共有するglm-dsaで、DFlashドラフトモデル向けに層入力を記録する変更（open・未マージ、1 commit、+109/-1、2 files）。修正前は--spec-type draft-dflash2が最初のリク… | 🟢 要実測 | \[事実\] CPUおよびCUDAでtest-llama-archsを実行（CPUで全167テスト通過）。実重みテスト: RTX PRO 6000 Blackwell 1基、commit 29bf7a1b… |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。

**[詳細レポート](https://github.com/takaodan/llm-watch/blob/reports/reports/judgments/2026-12-27T103002+0900-c2347bc0/README.md)**

- **\[Rust Frontend\]\[Multimodal\] Support image and video inputs for Muse Glimmer：** 未確認 — Buildkite CI（tests/entrypoints/e2e/frontend_parity）の実行結果およびマージ見込みは未確認。／モデル自体のライセンス原文・重み公開状況・ベンチマークはPR対象外（ランタイムPRのため該当なし／未確認）。
- **\[Bugfix\]\[MoE\]\[LoRA\] Stash unquantized hidden states during Triton MoE warmup：** 未確認 — GPU環境（Triton MoE経路）でのE2E起動およびOOM時のバッファ解放挙動は未確認。／CI結果およびコメント3件の詳細は未確認。
- **b13723：** 未確認 — AMD/Intel GPUを含む他ベンダーのVulkan環境での効果・回帰の有無は未確認。／第三者による性能再現は未確認。
- **model/parsers: select earliest block opener in CohereParser：** 未確認 — CIステータスおよび実モデル（Cohere系）でのストリーミング出力検証結果は未確認。／PRの収録リリースは未確認。
- **glm-dsa : record layer inputs for DFlash draft models：** 未確認 — glm-dsa実重みでの動作確認、推論速度（tok/s）の変化、品質評価は未確認。／第三者による再現は未確認。

<!-- verification-summary:end -->

## 関連ドキュメント

- [最新の検証結果と履歴](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md)
- 最新の検知結果はローカルの `reports/latest.md` で確認できます。
- [構築・運用ドキュメント](LLM動向%20監視環境%20構築ドキュメント.md)
- [判断用プロンプト](prompts/judge.txt)
