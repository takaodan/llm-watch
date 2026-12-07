# LLM Watch

**LLMモデルと推論ランタイムの更新情報を自動収集・検証・レポート化するPythonパイプライン**

GitHub、Hugging Face、arXivから新着候補を収集し、Codex CLIで一次ソース・対応環境・根拠の確度を確認します。検知結果と検証結果を履歴付きMarkdownレポートに保存し、最新の検証サマリーをこのREADMEに反映します。

## 自動検証レポート（最新から3件）

実際の検証結果から、更新内容と判定を抜粋しています。全件の根拠・評価環境は[最新の検証レポート](reports/README.md)をご覧ください。

<!-- verification-sample:start -->

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [v0.40.21](https://github.com/ollama/ollama/releases/tag/v0.40.21) | \[事実\] Qwen4-35B-A3Bの利用案内、llama.cpp b12973への更新、CUDA WoAプリセットへのsm120追加を収録。 | 🔵 要検討 | \[事実\] sm120追加の対象はRTX Pro 6000 Blackwell、llama_cuda_v13_windows_arm64プリセットで、投稿者はローカル動作確認を記載。 |
| 🆕 NEW [v0.40.21-rc0](https://github.com/ollama/ollama/releases/tag/v0.40.21-rc0) | \[事実\] タグのコミットはe0e7301で、本文はllama.cpp: version bump b12973 (#20145)。 | 🟡 保留 | \[事実\] llama.cpp更新であり、このタグ本文のハードウェア別評価条件は未確認。 |
| 🆕 NEW [v0.40.20](https://github.com/ollama/ollama/releases/tag/v0.40.20) | \[事実\] MedGemma 2の利用案内とMolmo 3対応を掲載し、Molmo 3のpointing・segmentationを含む空間理解機能を案内。 | 🟢 要実測 | \[事実\] Molmo 3はこのリリースではApple silicon対応と明記され、対応PRはMLXモデル追加とサーバーgrounding追加（ 、 、 、取得日2026-12-06）。 |

<!-- verification-sample:end -->

| 項目 | 内容 |
| --- | --- |
| 主な技術 | Python 3、Bash、GitHub API、Hugging Face、arXiv、Codex CLI |
| 情報の管理 | JSONLの候補データ、処理状態、実行ログ、実行単位のレポート |
| 検証の観点 | 公式情報・投稿者の測定・独立再現を区別し、環境や未確認事項を記録 |
| 運用 | 手動実行に対応。検知はcronやタスクスケジューラから実行可能 |

## システム構成

| 工程 | 処理 | 主なファイル |
| --- | --- | --- |
| 1. 検知 | GitHub、Hugging Face、arXivから新着候補を取得し、重複を避けて蓄積 | `detect.py`、`run.sh` |
| 2. 検証 | 未検証候補をバッチ処理し、根拠・環境・判定を構造化して記録 | `judge.py`、`run_judge.sh`、`prompts/judge.txt` |
| 3. レポート | 実行ごとの詳細を保存し、最新サマリーをREADMEへ反映 | `reports/`、`update_readme.py` |

検証結果は「要検討／要実測／保留／対象外」で整理します。「要検討」は採用や性能優位の確定を意味しません。判定の根拠、対応環境、未確認事項は各レポートに記録します。

判定表示: 🔵 要検討 · 🟢 要実測 · 🟡 保留 · 🔴 対象外

## セットアップ

### 前提環境

- Python 3（テスト環境は3.12.3）
- Linux、macOS、またはWSL2などのBash環境
- 検証を実行する場合はCodex CLIのインストールと認証
- Pythonの外部パッケージ依存はありません。標準ライブラリを使用します。
- GitHub APIの利用上限を緩和したい場合は、任意で`GITHUB_TOKEN`を設定します。

### 取得と初期設定

```bash
git clone https://github.com/takaodan/llm-watch.git
cd llm-watch

# 任意: GitHub API用トークンを設定（トークンなしでも実行可能）
export GITHUB_TOKEN="<GitHub token>"

# Codex CLIがPATHにない場合のみ設定
export CODEX_BIN="/path/to/codex"
```

検知スクリプトは`GITHUB_TOKEN`を環境変数から読み込みます。継続運用ではトークンをスクリプトやGit管理対象ファイルに直接書かず、適切な権限の環境ファイルなどから読み込んでください。検証にはCodex CLIのログイン済み環境が必要です。

## 実行方法

```bash
# 1. 新着情報を収集
./run.sh

# 2. 未検証候補を確認（Codex CLIを起動しない）
./run_judge.sh --prepare-only

# 3. 検証し、詳細レポートとREADMEサマリーを更新
./run_judge.sh
```

候補がない場合、検証ジョブはCodex CLIを起動しません。1回の処理件数は既定で最大20件です。`./run_judge.sh --limit 5`のように上限を指定できます。失敗した候補は未処理として残り、次回に再試行します。

実行ログは`logs/`、処理状態は`state/`に保存されます。これらとローカルの認証情報はGit管理対象外です。ジョブのスケジュール登録とGitHubへの自動pushは行いません。

## ファイル構成

| パス | 役割 | 更新タイミング |
| --- | --- | --- |
| `detect.py` / `run.sh` | 外部ソースから候補を収集 | 検知実行時 |
| `judge.py` / `run_judge.sh` | 未検証候補の抽出、Codex CLIによる検証、出力チェック | 検証実行時 |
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
| 2026-12-06 12:39:08 | 2026-12-06T12:33:25+09:00 | 2026-12-06T10:01:39+09:00 |

検証完了 18件 ／ 検証不能 2件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 8件 | 7件 | 5件 | 0件 |

\[推論\] Qwen4、MedGemma 2、Sico-GUI、Molmo3とOllamaの対応更新には追加検討の価値がある一方、未マージPR、商用利用条件、独立再現の確認範囲を分けて判断する必要がある（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [v0.40.21](https://github.com/ollama/ollama/releases/tag/v0.40.21) | \[事実\] Qwen4-35B-A3Bの利用案内、llama.cpp b12973への更新、CUDA WoAプリセットへのsm120追加を収録。 | 🔵 要検討 | \[事実\] sm120追加の対象はRTX Pro 6000 Blackwell、llama_cuda_v13_windows_arm64プリセットで、投稿者はローカル動作確認を記載。 |
| 🆕 NEW [v0.40.21-rc0](https://github.com/ollama/ollama/releases/tag/v0.40.21-rc0) | \[事実\] タグのコミットはe0e7301で、本文はllama.cpp: version bump b12973 (#20145)。 | 🟡 保留 | \[事実\] llama.cpp更新であり、このタグ本文のハードウェア別評価条件は未確認。 |
| 🆕 NEW [v0.40.20](https://github.com/ollama/ollama/releases/tag/v0.40.20) | \[事実\] MedGemma 2の利用案内とMolmo 3対応を掲載し、Molmo 3のpointing・segmentationを含む空間理解機能を案内。 | 🟢 要実測 | \[事実\] Molmo 3はこのリリースではApple silicon対応と明記され、対応PRはMLXモデル追加とサーバーgrounding追加（ 、 、 、取得日2026-12-06）。 |
| 🆕 NEW [v0.40.20-rc3](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc3) | \[事実\] コミット641fe1bを指し、server: add molmo3 grounding support (#20131)と記載。 | 🟡 保留 | \[事実\] Molmo 3サーバーgroundingが対象で、正式版のMolmo 3対応環境はApple silicon。 |
| 🆕 NEW [v0.40.20-rc2](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc2) | \[事実\] コミットb5f0eb2を指し、Add molmo3 model to MLX (#20126)と記載。 | 🟡 保留 | \[事実\] 対象バックエンドはMLXで、正式版のMolmo 3対応はApple silicon（ 、 、取得日2026-12-06）。 |
| 🆕 NEW [cmd: format model parameter count to 3 significant digits](https://github.com/ollama/ollama/pull/20201) | \[事実\] ollama showのパラメータ数表示を有効数字3桁にし、general.parameter_countが利用できなければDetails.ParameterSizeへフォールバックする提案。 | 🔵 要検討 | \[事実\] 対象はCLIのクライアント側表示で、PRはOpen、マージと収録リリースは未確認。 |
| 🆕 NEW [model/parsers: trim whitespace after the thinking close tag when it arrives in a later chunk](https://github.com/ollama/ollama/pull/20200) | \[事実\] thinking終了タグの後の空白が後続チャンクで届く場合も除去する修正案で、cogitoとdeepseek3パーサーの現状を説明。 | 🔵 要検討 | \[事実\] 対象はモデル出力パーサーで、PRはDraft、マージと収録版は未確認。 |
| 🆕 NEW [cli: set thinking levels according to the model](https://github.com/ollama/ollama/pull/20186) | \[事実\] CLIでモデルのthinking制御情報を保持し、モデルの対応能力に応じた制御へ変更する差分を確認。 | 🔵 要検討 | \[事実\] 対象はCLIで、PRはOpen、説明欄はNo description provided。 |
| 🆕 NEW [apicompattest: test compatible endpoints with the same model outputs](https://github.com/ollama/ollama/pull/20183) | \[事実\] 同じ疑似モデル出力をmessages、chat/completions、responsesの互換APIへ渡す共通テストの追加案。 | 🔵 要検討 | \[事実\] ストリームと非ストリームのAPIミドルウェアテストが対象で、PRはDraft、承認レビューはあるがマージされていない。 |
| 🆕 NEW [model/parsers: test Qwen3.5 thinking across chunk boundaries](https://github.com/ollama/ollama/pull/20172) | \[事実\] Qwen3.5のthinking内のツール呼び出し例を誤抽出しないことを、チャンク境界を変えて確認する回帰テスト案。 | 🔵 要検討 | \[事実\] PRはOpenで、投稿者は#19705の6fc1ea3にテストを適用し、go test ./model/parsers -count=1で266ケースを含むスイートが通過したと報告。 |
| 🆕 NEW [Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) | \[事実\] Transformers形式のFP8量子化重みを公開し、規模は35B with 3B activated, plus 20B n-gram embedding and 2B MTPと記載。 | 🟢 要実測 | \[事実\] 投稿者はTransformers、vLLM、SGLang、TokenSpeed互換を主張するが、FP8固有のハードウェア別評価条件は未確認。 |
| 🆕 NEW [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | \[事実\] 重みを公開し、規模は35B with 3B activated, plus 20B n-gram embedding and 2B MTPと記載し、公式FP8版も公開（ 、 、取得日2026-12-06）。 | 🟢 要実測 | \[事実\] 独立報告の一方はseppia/CUDA、RTX 4090、UD-IQ4_XS、ctx=32,768、tokens=256、temperature=0.0で、他方はRTX 3090を用いるvL… |
| 🆕 NEW [google/medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it) | \[事実\] 条件同意を要する重み公開で、仕様表はTotal Parameters 25.2B、3.8B activeと記載し、テキストと画像・動画等を入力する医療モデル。 | 🔵 要検討 | \[事実\] 投稿者の評価設定はtemperature=1.0、top_p=0.95、top_k=64で、評価用ハードウェアは未確認。 |
| 🆕 NEW [google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it) | \[事実\] 条件同意を要する重み公開で、denseモデルの規模は~8B including per-layer embeddings、4.5B effectiveと記載し、音声入力にも対応。 | 🔵 要検討 | \[事実\] 音声評価はMSEBフレームワークを使用し、評価設定はtemperature=1.0、top_p=0.95、top_k=64で、ハードウェアは未確認。 |
| 🆕 NEW [microsoft/Sico-GUI-9B](https://huggingface.co/microsoft/Sico-GUI-9B) | \[事実\] Android画面から構造化アクションを生成するGUIエージェントの重みを公開し、カードの規模表記は9B。 | 🟢 要実測 | \[事実\] 投稿者はAndroidWorldの116 tasks、最終チェックポイントのthree evaluation runsの平均を報告し、全報告結果でvLLM 0.24.0とTransforme… |
| 🆕 NEW [microsoft/Sico-GUI-4B](https://huggingface.co/microsoft/Sico-GUI-4B) | \[事実\] Android向けマルチモーダルGUIエージェントの重みを公開し、カードの規模表記は4B。 | 🟢 要実測 | \[事実\] AndroidWorldの116 tasks、three evaluation runsの平均で、投稿者はvLLM 0.24.0とTransformers 5.12.1を使用。 |
| 🆕 NEW [microsoft/Sico-GUI-2B](https://huggingface.co/microsoft/Sico-GUI-2B) | \[事実\] 候補リポジトリのページとREADMEを取得できず、この候補自身の公開内容は未確認。 | 🟡 保留（検証不能） | \[事実\] この候補自身のハードウェア、バックエンド、評価条件は取得不能により未確認。 |
| 🆕 NEW [microsoft/Sico-GUI-0.8B](https://huggingface.co/microsoft/Sico-GUI-0.8B) | \[事実\] Android GUIエージェントの重みを公開し、カードの規模表記は0.8B。 | 🟢 要実測 | \[事実\] 投稿者はAndroidWorldの116 tasks、three evaluation runsの平均、vLLM 0.24.0、Transformers 5.12.1を使用。 |
| 🆕 NEW [allenai/Molmo3-8B](https://huggingface.co/allenai/Molmo3-8B) | \[事実\] Molmo3-8Bの重みを公開し、空間・3D理解、pointing、segmentationを扱うマルチモーダルモデルとして案内。 | 🟢 要実測 | \[事実\] 投稿者の推論速度報告は自前vLLM実装、one H100、32 concurrent requestsで、画像入力の処理時間を提示。 |
| 🆕 NEW [allenai/vernier](https://huggingface.co/allenai/vernier) | \[事実\] リポジトリ、README、モデルAPIを取得できず、更新内容は未確認。 | 🟡 保留（検証不能） | \[事実\] ハードウェア、バックエンド、評価条件は取得不能により未確認。 |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](reports/judgments/2026-12-06T123143+0900-103c631d/README.md)**

- **v0.40.21：** 未確認 — \[事実\] ベンダーの性能値、独立性能再現、利用者実測は未確認で、重み・モデルパラメータ・モデル量子化はランタイム候補のため該当なし。／\[事実\] この版のLICENSE原文と商用利用条件は未確認。
- **v0.40.21-rc0：** 未確認 — \[事実\] 性能値、独立性能再現、利用者実測、LICENSE原文に基づく商用利用条件は未確認で、モデル固有項目は該当なし。
- **v0.40.20：** 未確認 — \[事実\] 性能値、独立性能再現、利用者実測、LICENSE原文に基づく商用利用条件は未確認で、モデル固有項目は該当なし。／\[事実\] 入力のイベント日時とページの表示日時に差があるため、公開日時の確定は保留し、本文の取得事実だけを採用。
- **v0.40.20-rc3：** 未確認 — \[事実\] RC単独の評価環境、ベンチマーク、独立性能再現、利用者実測、商用利用条件は未確認で、モデル固有項目は該当なし。
- **v0.40.20-rc2：** 未確認 — \[事実\] RC単独の性能値、独立性能再現、利用者実測、LICENSE原文に基づく商用利用条件は未確認で、モデル固有項目は該当なし。
- **cmd: format model parameter count to 3 significant digits：** 未確認 — \[事実\] ベンチマーク、独立性能再現、利用者実測、LICENSE原文と商用利用条件は未確認で、モデル固有項目は該当なし。
- **model/parsers: trim whitespace after the thinking close tag when it arrives in a later chunk：** 未確認 — \[事実\] ハードウェア別評価、性能値、独立性能再現、利用者実測、LICENSE原文と商用利用条件は未確認で、モデル固有項目は該当なし。
- **cli: set thinking levels according to the model：** 未確認 — \[事実\] 収録リリース、実機評価、性能値、独立性能再現、利用者実測、LICENSE原文と商用利用条件は未確認で、モデル固有項目は該当なし。
- **apicompattest: test compatible endpoints with the same model outputs：** 未確認 — \[事実\] 収録リリース、独立性能再現、利用者実測、LICENSE原文と商用利用条件は未確認で、モデル固有項目は該当なし。
- **model/parsers: test Qwen3.5 thinking across chunk boundaries：** 未確認 — \[事実\] 依存修正の最終状態、収録リリース、ハードウェア、推論性能、独立性能再現、利用者実測、商用利用条件は未確認で、モデル固有項目は該当なし。
- **Qwen/Qwen4-35B-A3B-FP8：** 未確認 — \[事実\] LICENSE原文、FP8固有のランタイム対応Issue・収録版、ベンダーベンチマーク値、独立再現、利用者実測は未確認。／\[事実\] 補助情報のパラメータ集計とカードの規模表記は集計範囲の照合が未確認のため、総数へ再計算せず原文表記を採用。
- **Qwen/Qwen4-35B-A3B：** 未確認 — \[事実\] 公式ベンチマーク画像の数値転記、同条件の独立品質再現、利用者実測、各エンジンの対応Issue・最小収録版は未確認。／\[事実\] パラメータ集計範囲の照合は未確認で、名称の35Bを全構成要素を含む総数とは扱わない。
- **google/medgemma-2-26B-A4B-it：** 未確認 — \[事実\] 商用利用条件、量子化版、モデル固有のランタイム対応Issue・収録版、独立再現、利用者実測は未確認。／\[事実\] 補助情報のパラメータ集計と仕様表の集計範囲は未確認のため、仕様表の25.2Bと3.8B activeを原文どおり採用。
- **google/medgemma-2-E4B-it：** 未確認 — \[事実\] LICENSE原文、量子化版、音声を含むランタイム対応Issue・収録版、独立再現、利用者実測は未確認。
- **microsoft/Sico-GUI-9B：** 未確認 — \[事実\] LICENSE原文、量子化版、MoE活性数、推論評価GPU、対応ランタイムのIssue・収録リリース、独立再現、利用者実測は未確認。
- **microsoft/Sico-GUI-4B：** 未確認 — \[事実\] LICENSE原文、量子化版、MoE活性数、評価GPU、ランタイム対応Issue・収録版、独立再現、利用者実測は未確認。
- **microsoft/Sico-GUI-2B：** 未確認 — \[事実\] 重みの公開状態、LICENSE原文と商用利用可否、パラメータ数と活性数、量子化版、対応ランタイム、ベンダー性能値、独立再現、利用者実測は未確認。／\[事実\] ページとresolve/main/README.mdの取得に失敗しており、取得不能を公開取り下げの証拠とは扱わない。
- **microsoft/Sico-GUI-0.8B：** 未確認 — \[事実\] LICENSE原文、量子化版、MoE活性数、推論評価GPU、ランタイム対応Issue・収録版、独立再現、利用者実測は未確認。
- **allenai/Molmo3-8B：** 未確認 — \[事実\] LICENSE原文と商用利用条件、正確な総パラメータ数・活性数、量子化版、独立性能再現、利用者実測、vLLM対応の正式収録版は未確認。
- **allenai/vernier：** 未確認 — \[事実\] 重み公開、LICENSE原文と商用利用可否、パラメータ数・活性数、量子化版、ランタイム対応、ベンダー性能値、独立再現、利用者実測は未確認。／\[事実\] 取得不能は公開取り下げやライセンス変更の証拠ではなく、その有無も未確認。

<!-- verification-summary:end -->

## 関連ドキュメント

- [検知結果と検証履歴](reports/README.md)
- [最新の検知結果](reports/latest.md)
- [構築・運用ドキュメント](LLM動向%20監視環境%20構築ドキュメント.md)
- [判断用プロンプト](prompts/judge.txt)
