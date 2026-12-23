# LLM Watch

**LLMモデルと推論ランタイムの更新情報を自動収集・検証・レポート化するPythonパイプライン**

- **収集の軸**：推論ランタイムのリリース・PR（GitHub: llama.cpp / vLLM / Ollama）、主要組織の新着モデル（Hugging Face）、小型LLM・量子化論文（arXiv）
- **検証の軸**：一次ソース（公式リポジトリ・論文・LICENSE原文）のみを照合し、公式発表・投稿者の測定・第三者による再現を区別。品質・速度・メモリ・新機能・不具合修正の観点と根拠の裏付け状況から、**要検討**（追加検討の価値あり）／**要実測**（性能・動作の確認が必要）／**保留**（情報不足・取得失敗）／**対象外** に分類し、評価環境・負の情報・未確認事項を記録

検証CLI（`agy` / Gemini CLI / Codex CLI、差し替え可能）で日次実行し、履歴付きMarkdownレポートを [reports ブランチ](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md) に公開します。

※ 監視対象（`config.json`）や検証・分類基準（`prompts/judge.txt`）は、導入後に用途へ合わせてカスタマイズできます。

## 自動検証レポート（最新から3件）

<!-- verification-sample:start -->

<p align="right">Updated 2026-12-23 10:31:19（JST）</p>

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [model/parsers: repair Gemma 4 tool calls with a trailing extra string delimiter](https://github.com/ollama/ollama/pull/20794) | Gemma 4のツール呼び出しパース時に、末尾の閉じ括弧直前に余分な`&lt;&#124;"&#124;&gt;`文字列区切りが出力された場合、単一の余分な`&lt;&#124;"&#124;&gt;`を削除してJSON変換・アンマーシャルを試みる狭い修復候補`repairGemma4TrailingExtraStringDelimiter`… | 🔵 要検討 | 対象ランタイム: ollama/ollama（Go）。パーサー単体テスト（go test / go vet / go build）。GPU/実モデル推論環境はPR本文に記載なし。 |
| New [model/parsers: preserve large integer tool arguments in DeepSeek V4.1](https://github.com/ollama/ollama/pull/20801) | DeepSeek V4.1のツール呼び出しで`lookup(id=9007199254740993)`等の大きな整数引数が`float64`経由で丸められる問題（#20452）に対し、Inkling 2の変換ヘルパーをDeepSeekと共有して大きな整数リテラルを正確に保持するP… | 🔵 要検討 | 対象ランタイム: ollama/ollama（Go）。固定DSML出力とPythonの整数デコーダ、および`go test -count=1 -race ./model/parsers ./api`に… |
| New [\[CI\] Adjust the Mooncake seeding time limit and disable model share test autotuning](https://github.com/vllm-project/vllm/pull/76874) | CIテスト`test_d2d_weight_seeding_cross_host`（Mooncake TCP、B200）のタイムアウト上限を10秒から30秒に引き上げ、`test_engine_model_share_e2e`でFlashInfer autotuningの無効化を… | 🔴 対象外 | CI環境: vLLM mainブランチ B200ジョブ（Mooncake TCP）、および検証環境 Python 3.12.3 / Linux aarch64 / GB200 / Mooncake 0… |

<!-- verification-sample:end -->

[最新の検証結果と履歴](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md)

| 項目 | 内容 |
| --- | --- |
| 主な技術 | Python 3、Bash、GitHub API、Hugging Face、arXiv、Antigravity CLI（`agy`）／Gemini CLI／Codex CLI |
| 情報の管理 | JSONLの候補データ、処理状態、実行ログ、実行単位のレポート |
| 検証の観点 | 公式情報・投稿者の測定・第三者による再現を区別し、環境や未確認事項を記録 |
| 運用 | 検知は6時間ごとにcron実行。検証（`agy`・最大5件）とレポート成果物のGitHub反映は毎日10:30にcron実行。バックエンド差し替え・手動実行にも対応 |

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

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-23 10:31:19 | 2026-12-23T10:30:58+09:00 | 2026-12-23T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 3件 | 1件 | 0件 | 1件 |

GitHub PR 5件を検証しました。ollamaのGemma 4ツール呼び出しパース修正（#20794）、ollamaのDeepSeek V4.1大きな整数引数丸め修正（#20801）、vLLMのRun:ai streamer不完全チェックポイント拒否修正（#76875）の3件は未マージの不具合修正として「要検討」、llama.cppのCUDA向けQ4_F DP4A・Tensor Core対応（#35531）はDraft・V100マイクロベンチマークのみのため「要実測」、vLLMのCIテスト閾値変更（#76874）は製品動作への直接変更がないため「対象外」と判定しました。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [model/parsers: repair Gemma 4 tool calls with a trailing extra string delimiter](https://github.com/ollama/ollama/pull/20794) | Gemma 4のツール呼び出しパース時に、末尾の閉じ括弧直前に余分な`&lt;&#124;"&#124;&gt;`文字列区切りが出力された場合、単一の余分な`&lt;&#124;"&#124;&gt;`を削除してJSON変換・アンマーシャルを試みる狭い修復候補`repairGemma4TrailingExtraStringDelimiter`… | 🔵 要検討 | 対象ランタイム: ollama/ollama（Go）。パーサー単体テスト（go test / go vet / go build）。GPU/実モデル推論環境はPR本文に記載なし。 |
| New [model/parsers: preserve large integer tool arguments in DeepSeek V4.1](https://github.com/ollama/ollama/pull/20801) | DeepSeek V4.1のツール呼び出しで`lookup(id=9007199254740993)`等の大きな整数引数が`float64`経由で丸められる問題（#20452）に対し、Inkling 2の変換ヘルパーをDeepSeekと共有して大きな整数リテラルを正確に保持するP… | 🔵 要検討 | 対象ランタイム: ollama/ollama（Go）。固定DSML出力とPythonの整数デコーダ、および`go test -count=1 -race ./model/parsers ./api`に… |
| New [\[CI\] Adjust the Mooncake seeding time limit and disable model share test autotuning](https://github.com/vllm-project/vllm/pull/76874) | CIテスト`test_d2d_weight_seeding_cross_host`（Mooncake TCP、B200）のタイムアウト上限を10秒から30秒に引き上げ、`test_engine_model_share_e2e`でFlashInfer autotuningの無効化を… | 🔴 対象外 | CI環境: vLLM mainブランチ B200ジョブ（Mooncake TCP）、および検証環境 Python 3.12.3 / Linux aarch64 / GB200 / Mooncake 0… |
| New [\[Bugfix\]\[Model Loader\] Reject incomplete checkpoints in the Run:ai streamer](https://github.com/vllm-project/vllm/pull/76875) | vLLMのRun:ai model streamerローダーで、重みやインデックス記載シャードが欠損した不完全なチェックポイントを拒否する修正PR（#75730）。4ファイル追加66行・削除3行。2026-12-23T10:30:58+09:00時点でopen（未マージ）。 | 🔵 要検討 | 対象ランタイム: vLLM（Run:ai streamerローダー）。投稿者の検証環境: RTX 3090、Python 3.14、モデル`Qwen/Qwen3-0.6B`（一部欠損）。CIではAMD… |
| New [ggml-cuda: add Q4_F DP4A and Tensor Core support](https://github.com/ggml-org/llama.cpp/pull/35531) | ggml-cudaに新量子化形式`Q4_F`のDP4A MMVQ/MMQおよび融合アンパック付きVolta W4A16 Tensor Coreカーネルを追加するDraft PR。PR #35521依存。57ファイル追加2669行・削除28行。2026-12-23T10:30:58… | 🟢 要実測 | 対象ランタイム・バックエンド: ggml-org/llama.cpp（CUDA / SM61・SM70）。投稿者のベンチマーク環境: V100 SXM2 @1Ghz（N=4096, K=4096、マイ… |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](https://github.com/takaodan/llm-watch/blob/reports/reports/judgments/2026-12-23T103002+0900-ca453eab/README.md)**

- **model/parsers: repair Gemma 4 tool calls with a trailing extra string delimiter：** 未確認 — 収録リリース・マージ時期（未マージ）。／実モデル（Gemma 4）を用いたエンドツーエンドのツール呼び出し検証結果。／第三者による独立再現。／モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。
- **model/parsers: preserve large integer tool arguments in DeepSeek V4.1：** 未確認 — 収録リリース・マージ時期（未マージ）。／実モデル推論での動作確認。／第三者による独立再現。／モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。
- **\[CI\] Adjust the Mooncake seeding time limit and disable model share test autotuning：** 未確認 — 収録リリース番号（未確認）。／PR本文で保留とされた2回目のGB200 GPU検証結果。／モデル重み・ライセンス等のモデル固有項目はCI PRのため該当なし。
- **\[Bugfix\]\[Model Loader\] Reject incomplete checkpoints in the Run:ai streamer：** 未確認 — 収録リリース・マージ時期（未マージ）。／オブジェクトストレージ利用時および`secondary_weights`利用モデル（Ultravox、Kimi-Audio等）での実動確認。／第三者による独立再現。／モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。
- **ggml-cuda: add Q4_F DP4A and Tensor Core support：** 未確認 — 依存PR #35521のマージ状況および本PRの収録リリース（未マージ）。／フルモデルでの推論速度・品質（perplexity等）ベンチマーク。／Volta（SM70）・SM61以外の新しいGPUアーキテクチャでの動作と性能。／第三者による独立再現。／モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当な…

<!-- verification-summary:end -->

## 関連ドキュメント

- [最新の検証結果と履歴](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md)
- 最新の検知結果はローカルの `reports/latest.md` で確認できます。
- [構築・運用ドキュメント](LLM動向%20監視環境%20構築ドキュメント.md)
- [判断用プロンプト](prompts/judge.txt)
