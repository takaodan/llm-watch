# LLM Watch

**LLMと推論ランタイムの更新情報を自動で収集・検証し、レポートを作成するPythonパイプライン**

- **収集対象**：推論ランタイムのリリース・PR（GitHub: llama.cpp / vLLM / Ollama）、主要組織の新着モデル（Hugging Face）、小型LLM・量子化論文（arXiv）
- **検証方法と判定基準**：一次ソース（公式リポジトリ・論文・LICENSE原文）のみを照合し、公式発表・投稿者の測定・第三者による再現を区別。品質・速度・メモリ・新機能・不具合修正の観点と根拠の確かさから、**要検討**（追加検討の価値あり）／**要実測**（性能・動作の確認が必要）／**保留**（情報不足・取得失敗）／**対象外** に分類し、評価環境・不具合・制約・注意点・未確認事項を記録

検証CLI（`agy` / Gemini CLI / Codex CLI、差し替え可能）で日次実行し、履歴付きMarkdownレポートを [reports ブランチ](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md) に公開します。

※ 監視対象（`config.json`）や検証・分類基準（`prompts/judge.txt`）は、導入後に用途へ合わせてカスタマイズできます。

## 自動検証レポート（最新から3件）

直近の検証回から、検知日時が新しい順に3件を表示します。同時に検知した場合は発生日時が新しい順に並べます。3件未満の場合は全件を表示します。

<!-- verification-sample:start -->

<p align="right">Updated 2026-12-26 17:35:55（JST）</p>

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Bugfix\]\[Model Loader\] Reject a layerwise reload that misses a stacked-parameter shard](https://github.com/vllm-project/vllm/pull/77967) | \[事実\] vLLMのレイヤー単位の重み再読み込みで、結合パラメータの構成要素が欠けている場合にValueErrorを送出する修正案。PRは未マージ。 | 🔵 要検討 | \[事実\] 投稿者はmacOSのローカル補助プラグインを使用し、CUDA_VISIBLE_DEVICES=""、VLLM_TARGET_DEVICE=cpu、HF_HUB_OFFLINE=1でpytes… |
| New [b13719](https://github.com/ggml-org/llama.cpp/releases/tag/b13719) | \[事実\] llama.cpp b13719は、SYCLのFlash Attentionで共有マスクを走査する際にsequence % ne33を使う修正を収録。PR #35355はマージ済み。 | 🟢 要実測 | \[事実\] Intel Arc Pro B70（Battlemage BMG-G31）、oneAPI 2026.2、Ubuntu 24.04、kernel 6.17、SYCL0でFLASH_ATTN_E… |
| New [b13718](https://github.com/ggml-org/llama.cpp/releases/tag/b13718) | \[事実\] llama.cpp b13718はSYCLのGGML_OP_FLASH_ATTN_EXTでkv_rows（src\[5\]）に対応。PR #33487はマージ済み。 | 🟢 要実測 | \[事実\] 投稿者はIntel Arc Pro B70、SYCL、Muse-Glimmer-30B Q6_K_L、llama-benchの-fa 1で評価し、mtp-benchではDFlash2を併用。… |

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

- Python 3.10以上（Linux環境）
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

モデルは `--model`、バックエンド別の環境変数（`AGY_MODEL`、`CODEX_MODEL`、`GEMINI_MODEL`）、`config.json` の `judge_models` の順に選びます。未指定または設定値が `null` の場合は各CLIの既定値を使います。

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

候補がない場合、検証ジョブは検証CLIを起動しません。1回の処理件数は手動実行の既定で最大20件です。`./run_judge.sh --limit 5`のように上限を指定できます。検証に失敗した候補は、次回以降も抽出条件を満たす場合に再試行します。部分成功の回で同じ候補の失敗を3回連続で記録すると、自動で除外します。全件失敗時は既読状態も失敗回数も更新しません。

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

[変更前後のファイル構成と機能の分担](docs/refactoring.md#変更前後のファイル構成)を図で比較できます。[回帰テストの手順](docs/refactoring.md#回帰テスト)も参照してください。

| パス | 役割 | 更新タイミング |
| --- | --- | --- |
| `config.json` | 監視ソースと既定の検証バックエンド（`judge_backend` / `judge_models`） | 手動編集 |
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
| 2026-12-26 17:35:55 | 2026-12-26T17:34:16+09:00 | 2026-12-26T12:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 3件 | 2件 | 0件 | 0件 |

\[事実\] llama.cppはSYCL向けに共有マスクの誤読修正とKVキャッシュ処理の改善を公開した。vLLMの重み再読み込みとツール呼び出しの修正、llama.cppのF16プーリング対応は未マージ。\[推論\] 公開済みのSYCL変更は正確性と長文処理性能の両面で要実測、未マージの修正は要検討とする。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Bugfix\]\[Model Loader\] Reject a layerwise reload that misses a stacked-parameter shard](https://github.com/vllm-project/vllm/pull/77967) | \[事実\] vLLMのレイヤー単位の重み再読み込みで、結合パラメータの構成要素が欠けている場合にValueErrorを送出する修正案。PRは未マージ。 | 🔵 要検討 | \[事実\] 投稿者はmacOSのローカル補助プラグインを使用し、CUDA_VISIBLE_DEVICES=""、VLLM_TARGET_DEVICE=cpu、HF_HUB_OFFLINE=1でpytes… |
| New [b13719](https://github.com/ggml-org/llama.cpp/releases/tag/b13719) | \[事実\] llama.cpp b13719は、SYCLのFlash Attentionで共有マスクを走査する際にsequence % ne33を使う修正を収録。PR #35355はマージ済み。 | 🟢 要実測 | \[事実\] Intel Arc Pro B70（Battlemage BMG-G31）、oneAPI 2026.2、Ubuntu 24.04、kernel 6.17、SYCL0でFLASH_ATTN_E… |
| New [b13718](https://github.com/ggml-org/llama.cpp/releases/tag/b13718) | \[事実\] llama.cpp b13718はSYCLのGGML_OP_FLASH_ATTN_EXTでkv_rows（src\[5\]）に対応。PR #33487はマージ済み。 | 🟢 要実測 | \[事実\] 投稿者はIntel Arc Pro B70、SYCL、Muse-Glimmer-30B Q6_K_L、llama-benchの-fa 1で評価し、mtp-benchではDFlash2を併用。… |
| New [\[Bugfix\]\[Tool Parser\] Support self-closing DeepSeek DSML invoke tags](https://github.com/vllm-project/vllm/pull/77958) | \[事実\] vLLMのDeepSeek向けPython・Rustパーサーで、自己終了形式のDSML invokeタグをストリーミングと非ストリーミングの両方で処理する修正案。PRは未マージ。 | 🔵 要検討 | \[事実\] 投稿者はローカル環境でPythonのpytestとRustのcargo test --locked --offline -p vllm-parser --libを実行。Python側はV3.… |
| New [sycl : support F16 input in POOL_1D and POOL_2D](https://github.com/ggml-org/llama.cpp/pull/35919) | \[事実\] llama.cppのSYCLバックエンドでPOOL_1DとPOOL_2DのF16入力をサポートし、カーネルが読み取れない型をsupports_opで拒否する修正案。PRは未マージ。 | 🔵 要検討 | \[事実\] Intel Arc Pro B70、Level Zero、oneAPI 2026.2、SYCL0でtest-backend-opsを演算別に実行。 |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。

**[詳細レポート](https://github.com/takaodan/llm-watch/blob/reports/reports/judgments/2026-12-26T173314+0900-4d6e3c14/README.md)**

- **\[Bugfix\]\[Model Loader\] Reject a layerwise reload that misses a stacked-parameter shard：** 未確認 — \[事実\] 収録リリース、GPUでの動作、推論性能、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **b13719：** 未確認 — \[事実\] 他のSYCLデバイスでの正確性、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **b13718：** 未確認 — \[事実\] b13718単体でのempty_slice=1の結果、投稿者と同条件での第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **\[Bugfix\]\[Tool Parser\] Support self-closing DeepSeek DSML invoke tags：** 未確認 — \[事実\] 収録リリース、実モデルを使った推論速度、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **sycl : support F16 input in POOL_1D and POOL_2D：** 未確認 — \[事実\] 収録リリース、実モデルでの動作と速度、メモリ使用量、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。

<!-- verification-summary:end -->

## 関連ドキュメント

- [最新の検証結果と履歴](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md)
- 最新の検知結果はローカルの `reports/latest.md` で確認できます。
- [構築・運用ドキュメント](LLM動向%20監視環境%20構築ドキュメント.md)
- [判断用プロンプト](prompts/judge.txt)
