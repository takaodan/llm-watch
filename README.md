# LLM Watch

**LLMモデルと推論ランタイムの更新情報を自動収集・検証・レポート化するPythonパイプライン**

GitHub、Hugging Face、arXivから新着候補を収集し、検証CLI（Antigravity CLI `agy`／Gemini CLI／Codex CLI、差し替え可能）で一次ソース・対応環境・根拠の確度を確認します。検知結果と検証結果を履歴付きMarkdownレポートに保存し、最新の検証サマリーをREADMEに反映します。

## 自動検証レポート（最新から3件）

実際の検証結果から、更新内容と判定を抜粋しています。全件の根拠・評価環境は[最新の検証レポート](reports/README.md)をご覧ください。

<!-- verification-sample:start -->

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [microsoft/Sico-GUI-2B](https://huggingface.co/microsoft/Sico-GUI-2B) | \[事実\] Microsoft Sico プロジェクトによる Android 向けマルチモーダル GUI エージェントモデル microsoft/Sico-GUI-2B が 2026-12-04 に重み公開（model.safetensors, BF16, gated=false,… | 🟢 要実測 | \[事実\] 学習環境: 8 x NVIDIA H20、7ラウンド合計3.2日。公式推論・評価環境: Python 3.10+、2B BF16 格納可能な GPU、vLLM 0.24.0、Transfor… |
| 🆕 NEW [allenai/vernier](https://huggingface.co/allenai/vernier) | \[事実\] Allen Institute for AI（Ai2）による高解像度気象ダウンスケーリングモデル allenai/vernier が重み公開（PyTorch .pt 形式6チェックポイント、gated=false,  ,  , 2026-12-16）。NOAA の 3 … | 🔴 対象外 | \[事実\] 学習環境: NVIDIA H100 80GB（8基/run）および NVIDIA B200（4基/run）、6チェックポイント計約 610 H100 GPU 時間、学習データ 525 GB。… |
| 🆕 NEW [allenai/Molmo3-4B](https://huggingface.co/allenai/Molmo3-4B) | \[事実\] Allen Institute for AI（Ai2）による空間・3D 理解および 2D/3D グラウンディング特化型マルチモーダル VLM allenai/Molmo3-4B が重み公開（F32 safetensors 4分割、約 20 GB、gated=false,… | 🟢 要実測 | \[事実\] 学習環境: NVIDIA B300 約 4,000 GPU 時間（ステージあたり 32–64 GPU、約3日）。公式推論要件: 推奨 GPU 16 GB 以上（fp32 重みディスク約 20… |

<!-- verification-sample:end -->

| 項目 | 内容 |
| --- | --- |
| 主な技術 | Python 3、Bash、GitHub API、Hugging Face、arXiv、Antigravity CLI（`agy`）／Gemini CLI／Codex CLI |
| 情報の管理 | JSONLの候補データ、処理状態、実行ログ、実行単位のレポート |
| 検証の観点 | 公式情報・投稿者の測定・独立再現を区別し、環境や未確認事項を記録 |
| 運用 | 検知は6時間ごとにcron実行。検証（`agy`・最大10件）とレポート成果物のGitHub反映は毎日6:15にcron実行。バックエンド差し替え・手動実行にも対応 |

## システム構成

| 工程 | 処理 | 主なファイル |
| --- | --- | --- |
| 1. 検知 | GitHub、Hugging Face、arXivから新着候補を取得し、重複を避けて蓄積 | `detect.py`、`run.sh` |
| 2. 検証 | 未検証候補をバッチ処理し、根拠・環境・判定を構造化して記録（バックエンド差し替え対応） | `judge.py`、`run_judge.sh`、`run_judge_cron.sh`、`prompts/judge.txt` |
| 3. レポート | 実行ごとの詳細を保存し、最新サマリーをREADMEへ反映（cron実行時はレポートのみ自動push） | `reports/`、`update_readme.py` |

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

実行ログは`logs/`、処理状態は`state/`に保存されます。これらとローカルの認証情報はGit管理対象外です。cronでは収集ジョブ（`run.sh`）をJSTの0時・6時・12時・18時に、日次検証ジョブ（`run_judge_cron.sh`、`agy`バックエンド・最大10件）を毎日JST 6:15に実行しています。日次検証ジョブは検証成功時にレポート成果物（`README.md`・`reports/README.md`・生成された`reports/judgments/<実行ID>/`）のみを`git commit --only`でGitHubへ自動pushし、ソースコードの変更は自動pushしません。

## ファイル構成

| パス | 役割 | 更新タイミング |
| --- | --- | --- |
| `config.json` | 監視ソースと既定の検証バックエンド（`judge_backend` / `judge_model`） | 手動編集 |
| `detect.py` / `run.sh` | 外部ソースから候補を収集 | 検知実行時 |
| `judge.py` / `run_judge.sh` | 未検証候補の抽出、検証CLI（`agy`／`gemini`／`codex`）による検証、出力チェック | 検証実行時 |
| `run_judge_cron.sh` | 毎日6:15のcron検証（`agy`・最大10件）とレポート成果物のみの自動commit・push | cron実行時 |
| `prompts/judge.txt` / `schemas/` | 判定基準と出力形式 | 手動編集 |
| `reports/items.jsonl` | 検知した候補データ | 検知時に追記 |
| `reports/latest.md` | 最新の検知結果 | 検知実行時 |
| `reports/README.md` | 最新の検証サマリーと実行履歴 | 検証実行時 |
| `reports/judgments/<実行ID>/` | 実行単位の詳細レポートと記録 | 検証実行時に新規作成 |
| `update_readme.py` | レポートのサマリー領域をREADMEへ転記 | 検証実行時 |

## 最新の自動検証レポート

以下は最新の検証結果から自動転記されたサマリーです。詳しい根拠や未確認事項は、[検証履歴と詳細レポート](reports/README.md)を参照してください。

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-16 18:22:36 | 2026-12-16T18:21:19+09:00 | 2026-12-06T10:01:39+09:00 |

検証完了 3件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 0件 | 2件 | 0件 | 1件 |

3候補すべてを一次ソースから検証した。microsoft/Sico-GUI-2B（2.21B・MIT/ベースApache 2.0のAndroid向けGUIエージェント）とallenai/Molmo3-4B（4.88B・Apache 2.0だが非商用学習データ混在の注意書きあり、2D/3Dグラウンディング統合VLM）はいずれも公式ベンチマークの独立再現や量子化時タスク精度・実測速度が未確認であるため要実測とした。特にMolmo3-4BはTransformersの未マージ不具合修正、vLLM本体のgrounding非対応、llama.cpp本家未対応、Q4量子化時のpointing劣化報告に留意が必要である。allenai/vernierはテキストを扱わない129M/142Mの気象ダウンスケーリング専用モデルであるため対象外とした。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [microsoft/Sico-GUI-2B](https://huggingface.co/microsoft/Sico-GUI-2B) | \[事実\] Microsoft Sico プロジェクトによる Android 向けマルチモーダル GUI エージェントモデル microsoft/Sico-GUI-2B が 2026-12-04 に重み公開（model.safetensors, BF16, gated=false,… | 🟢 要実測 | \[事実\] 学習環境: 8 x NVIDIA H20、7ラウンド合計3.2日。公式推論・評価環境: Python 3.10+、2B BF16 格納可能な GPU、vLLM 0.24.0、Transfor… |
| 🆕 NEW [allenai/vernier](https://huggingface.co/allenai/vernier) | \[事実\] Allen Institute for AI（Ai2）による高解像度気象ダウンスケーリングモデル allenai/vernier が重み公開（PyTorch .pt 形式6チェックポイント、gated=false,  ,  , 2026-12-16）。NOAA の 3 … | 🔴 対象外 | \[事実\] 学習環境: NVIDIA H100 80GB（8基/run）および NVIDIA B200（4基/run）、6チェックポイント計約 610 H100 GPU 時間、学習データ 525 GB。… |
| 🆕 NEW [allenai/Molmo3-4B](https://huggingface.co/allenai/Molmo3-4B) | \[事実\] Allen Institute for AI（Ai2）による空間・3D 理解および 2D/3D グラウンディング特化型マルチモーダル VLM allenai/Molmo3-4B が重み公開（F32 safetensors 4分割、約 20 GB、gated=false,… | 🟢 要実測 | \[事実\] 学習環境: NVIDIA B300 約 4,000 GPU 時間（ステージあたり 32–64 GPU、約3日）。公式推論要件: 推奨 GPU 16 GB 以上（fp32 重みディスク約 20… |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](reports/judgments/2026-12-16T181730+0900-bbdd5775/README.md)**

- **microsoft/Sico-GUI-2B：** 未確認 — \[事実\] AndroidWorld（116タスク）における独立した第三者による再現結果は未確認。／\[事実\] 公式 Model Card および公開一次ソース上で、推論スループット（tok/s）、1ステップあたりレイテンシ、実測 VRAM 使用量は未確認。／\[事実\] コミュニティ GGUF（Xylolabs 等）や ML…
- **allenai/vernier：** 未確認 — \[事実\] 独立した第三者による気象予測精度の再現検証は未確認。／\[事実\] 量子化版（GGUF 等）の存在は未確認。／\[事実\] 根拠URL再照合による撤回事項は該当なし。
- **allenai/Molmo3-4B：** 未確認 — \[事実\] 公式 Model Card に記載された 3D 理解・グラウンディング・ロボット操作ベンチマーク値に対する独立した第三者再現は未確認。／\[事実\] 学習に用いられた「学術・非商用研究限定」サードパーティデータセットの具体範囲が商用利用の法的可否に与える影響は、技術レポートおよび個別データセット規約の精査が未了の…

<!-- verification-summary:end -->

## 関連ドキュメント

- [検知結果と検証履歴](reports/README.md)
- [最新の検知結果](reports/latest.md)
- [構築・運用ドキュメント](LLM動向%20監視環境%20構築ドキュメント.md)
- [判断用プロンプト](prompts/judge.txt)
