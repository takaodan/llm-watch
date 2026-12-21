# LLM Watch

**LLMモデルと推論ランタイムの更新情報を自動収集・検証・レポート化するPythonパイプライン**

GitHub、Hugging Face、arXivから新着候補を収集し、検証CLI（Antigravity CLI `agy`／Gemini CLI／Codex CLI、差し替え可能）で一次ソース・対応環境・根拠の確度を確認します。検知結果と検証結果を履歴付きMarkdownレポートに保存し、日次検証の結果は [reports ブランチ](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md) に公開します。

## 自動検証レポート（最新から3件）

<!-- verification-sample:start -->

<p align="right">Updated 2026-12-21 10:30:53（JST）</p>

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Perf\]\[Model\] Limit workspace for BF16 FlashInfer CUTLASS experts](https://github.com/vllm-project/vllm/pull/75967) | FlashInfer CUTLASS BF16 expertsのワークスペースをcutlass_moe_chunk_sizeでチャンク分割制限可能にし、CPU重みオフロード時の残差融合維持、GDPプリフィル分割計画再利用、SDSA等長クエリ計算の簡略化を行うvLLM PR（ope… | 🔵 要検討 | 対象: vLLM（NVIDIA GPU / FlashInfer CUTLASS BF16 experts、CPU重みオフロード）。モデル固有項目は該当なし。評価環境・CUDA/精度/サービング条件は… |
| New [\[MM\] Support mm_device_do_normalize for HyperCLOVA X V2](https://github.com/vllm-project/vllm/pull/75973) | HyperCLOVA X V2（HCXVisionV2ForCausalLM）でデバイス側入力正規化（mm_device_do_normalize）をサポートするvLLM PR（open、未マージ）。 | 🔵 要検討 | 対象: vLLMマルチモーダル（HCXVisionV2ForCausalLM、120GB以上のGPUメモリ環境）。モデル固有項目は該当なし。 |
| New [\[KV Offload\] Support KVCR NIXL SSD Pooling G3 configuration](https://github.com/vllm-project/vllm/pull/75983) | KVCR二次ティアにNIXL SSD Pooling（ssd_pooling_g3）をG3バックエンドとして追加し、ローカルDPランクごとのストレージターゲット選択をサポートするvLLM PR（open、未マージ）。 | 🔵 要検討 | 対象: vLLM KV Offload（KVCR、NIXL SSD Pooling、Python 3.12.3、vLLM 3553aaeae0eb7f8f1ba2a02f1c9cd99156baee6… |

<!-- verification-sample:end -->

[最新の検証結果と履歴](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md)

| 項目 | 内容 |
| --- | --- |
| 主な技術 | Python 3、Bash、GitHub API、Hugging Face、arXiv、Antigravity CLI（`agy`）／Gemini CLI／Codex CLI |
| 情報の管理 | JSONLの候補データ、処理状態、実行ログ、実行単位のレポート |
| 検証の観点 | 公式情報・投稿者の測定・独立再現を区別し、環境や未確認事項を記録 |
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

収集は毎日 JST 0・6・12・18 時、検証は 10:30 にローカル cron で実行します。検証には agy の `gemini-4-hydrogen-low` を使い、直近24時間の未検証候補を新しい順に最大5件処理します。入力と Chatbot 用の詳細結果はローカルの `reports/`、既読情報は `state/` に保持します。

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
| 2026-12-21 10:30:53 | 2026-12-21T10:30:28+09:00 | 2026-12-21T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 5件 | 0件 | 0件 | 0件 |

vLLMの未マージPR 5件を一次ソースで確認し、いずれも性能・機能・不具合修正の観点から要検討と判定しました。独立再現はいずれも未確認です。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [\[Perf\]\[Model\] Limit workspace for BF16 FlashInfer CUTLASS experts](https://github.com/vllm-project/vllm/pull/75967) | FlashInfer CUTLASS BF16 expertsのワークスペースをcutlass_moe_chunk_sizeでチャンク分割制限可能にし、CPU重みオフロード時の残差融合維持、GDPプリフィル分割計画再利用、SDSA等長クエリ計算の簡略化を行うvLLM PR（ope… | 🔵 要検討 | 対象: vLLM（NVIDIA GPU / FlashInfer CUTLASS BF16 experts、CPU重みオフロード）。モデル固有項目は該当なし。評価環境・CUDA/精度/サービング条件は… |
| 🆕 NEW [\[MM\] Support mm_device_do_normalize for HyperCLOVA X V2](https://github.com/vllm-project/vllm/pull/75973) | HyperCLOVA X V2（HCXVisionV2ForCausalLM）でデバイス側入力正規化（mm_device_do_normalize）をサポートするvLLM PR（open、未マージ）。 | 🔵 要検討 | 対象: vLLMマルチモーダル（HCXVisionV2ForCausalLM、120GB以上のGPUメモリ環境）。モデル固有項目は該当なし。 |
| 🆕 NEW [\[KV Offload\] Support KVCR NIXL SSD Pooling G3 configuration](https://github.com/vllm-project/vllm/pull/75983) | KVCR二次ティアにNIXL SSD Pooling（ssd_pooling_g3）をG3バックエンドとして追加し、ローカルDPランクごとのストレージターゲット選択をサポートするvLLM PR（open、未マージ）。 | 🔵 要検討 | 対象: vLLM KV Offload（KVCR、NIXL SSD Pooling、Python 3.12.3、vLLM 3553aaeae0eb7f8f1ba2a02f1c9cd99156baee6… |
| 🆕 NEW [\[Bugfix\]\[Model Loader\] Seed dummy weights by parameter name and global expert ID](https://github.com/vllm-project/vllm/pull/75993) | DummyModelLoaderでダミー重みのシードをパラメータのフルパス名とグローバルエキスパートIDから生成するように修正するvLLM PR（open、未マージ、Fixes #75939）。 | 🔵 要検討 | 対象: vLLM Model Loader（DummyModelLoader、MoE / Expert Parallel構成）。モデル固有項目は該当なし。テスト・ベンチマーク環境は未確認。 |
| 🆕 NEW [\[Attention\] Support nvfp4_4over6 KV cache on FlashInfer FA2 path](https://github.com/vllm-project/vllm/pull/75999) | FlashInfer FA2パス（SM80、SM90、SM120）でnvfp4_4over6 KVキャッシュをサポートするvLLM PR（open、未マージ）。 | 🔵 要検討 | 対象: vLLM Attention（FlashInfer FA2パス、SM80/SM90/SM120、FlashInfer 0.7.7、A100 80GBで動作確認）。モデル固有項目は該当なし。 |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](https://github.com/takaodan/llm-watch/blob/reports/reports/judgments/2026-12-21T103001+0900-0a13532e/README.md)**

- **\[Perf\]\[Model\] Limit workspace for BF16 FlashInfer CUTLASS experts：** 未確認 — CUDA実行結果・精度評価・サービングベンチマーク値／収録リリースバージョン／第三者による独立再現の有無
- **\[MM\] Support mm_device_do_normalize for HyperCLOVA X V2：** 未確認 — 収録リリースバージョン／第三者による独立再現の有無
- **\[KV Offload\] Support KVCR NIXL SSD Pooling G3 configuration：** 未確認 — サービングベンチマークのコマンド・条件・生出力／収録リリースバージョン／第三者による独立再現の有無
- **\[Bugfix\]\[Model Loader\] Seed dummy weights by parameter name and global expert ID：** 未確認 — テスト実行結果と評価環境／収録リリースバージョン／第三者による独立再現の有無
- **\[Attention\] Support nvfp4_4over6 KV cache on FlashInfer FA2 path：** 未確認 — 実モデルでの精度・スループット評価結果／収録リリースバージョン／第三者による独立再現の有無

<!-- verification-summary:end -->

## 関連ドキュメント

- [最新の検証結果と履歴](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md)
- 最新の検知結果はローカルの `reports/latest.md` で確認できます。
- [構築・運用ドキュメント](LLM動向%20監視環境%20構築ドキュメント.md)
- [判断用プロンプト](prompts/judge.txt)
