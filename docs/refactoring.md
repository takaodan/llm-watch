# 保守方針と回帰テスト

検知、検証、公開、通知を個別に実行できる構成を保つ。既存のCLI、cron、保存形式、Gitの公開経路を維持し、Python標準ライブラリで実装する。

## 変更前後のファイル構成

変更前は [a5f8b7b](https://github.com/takaodan/llm-watch/tree/a5f8b7b) を基準とする。起動するスクリプトは同じで、検証・通知の内部処理と共通定義を `llm_watch/` に移した。

```text
変更前                              変更後
llm-watch/                          llm-watch/
├── detect.py                       ├── detect.py
├── judge.py           522行         ├── judge.py           211行
├── post_chatbot.py    782行         ├── post_chatbot.py    334行
├── update_readme.py                ├── update_readme.py
├── verify.py                       ├── verify.py
└── scripts/                        ├── scripts/
    ├── publish_reports.py          │   ├── publish_reports.py
    └── git_sync.py                 │   └── git_sync.py
                                    └── llm_watch/          新設
                                        ├── __init__.py
                                        ├── backends.py
                                        ├── validation.py
                                        ├── reporting.py
                                        ├── enrichment.py
                                        ├── chatbot_formatter.py
                                        ├── chatbot_client.py
                                        ├── models.py
                                        └── storage.py
```

図は実行時のPythonファイルに絞った。行数は分割した時点の各ファイルの長さを示す。運用時はルートのスクリプトと `llm_watch/` を一緒に配置する。

## 機能の分担はどう変わったか

矢印は各スクリプトが担当する処理の移動先を示す。変更後も `judge.py` が検証の順序と既読状態を、`post_chatbot.py` が通知対象と送信済み状態を管理する。

```mermaid
flowchart LR
    subgraph before["変更前"]
        J["judge.py<br/>検証の制御・CLI実行・結果検査・描画"]
        P["post_chatbot.py<br/>通知の制御・追加取得・整形・通信"]
    end
    subgraph after["変更後"]
        J1["judge.py<br/>候補選択・実行制御・既読管理"]
        J2["backends.py<br/>モデル選択・CLI実行"]
        J3["validation.py<br/>候補ID・出典・日時の検査"]
        J4["reporting.py<br/>サマリー・詳細・履歴"]
        P1["post_chatbot.py<br/>対象選択・送信制御・送信済み管理"]
        P2["enrichment.py<br/>一次情報の追加取得"]
        P3["chatbot_formatter.py<br/>本文の整形・分割"]
        P4["chatbot_client.py<br/>認証・API通信"]
    end
    J --> J1 & J2 & J3 & J4
    P --> P1 & P2 & P3 & P4
```

共通処理も整理した。候補IDや判定アイコンは [models.py](../llm_watch/models.py) に集約し、検証と通知で同じ候補を識別できるようにした。新着候補の読み込みと状態ファイルの保存には [storage.py](../llm_watch/storage.py) を使う。

### 変更後のデータの流れ

検知結果からは検証と通知の両方に進める。Chabotに検証結果を送る場合も、GitHubへの公開を待つ必要はない。

```mermaid
flowchart TD
    D["detect.py"] --> I[("reports/items.jsonl")]
    I --> J["judge.py"]
    J --> R[("reports/judgments/ 実行ごとの検証結果")]
    J -->|定期実行で公開待ち情報を保存| Q["pending-report.json"]
    Q --> G["scripts/publish_reports.py<br/>scripts/git_sync.py"]
    R --> G
    G --> B["GitHub reports ブランチ"]
    B -->|GitHub Actions| U["update_readme.py"]
    U --> M["main の README"]
    I -->|--source items| P["post_chatbot.py"]
    R -->|--source judgments| P
    P --> C["Chabot"]
```

図の公開経路は定期実行時のもの。手動の `./run_judge.sh` はローカルのレポートとREADMEを更新する。

## 変更の順序

1. モデル選択、分割投稿の再送、入力異常、検知の二重起動をテストで再現して修正する。
2. 検証CLI、結果の検査、表示、通知先との通信を分離する。各段階で既存のテストも実行する。
3. 判定区分やファイル保存など複数の処理で必要な定義を共有し、プロンプトには検証と文章生成に必要な指示を残す。
4. CIでテストを継続する。外部投稿や本番データの更新をテストに含めない。

## 処理の分担

| 変更する内容 | 主な変更先 |
| --- | --- |
| 収集・重複排除・二重起動防止 | `detect.py` |
| 候補の抽出・検証の実行順・失敗回数と既読状態 | `judge.py` |
| CLIの選択・モデルの解決・応答形式の違い | `llm_watch/backends.py` |
| 候補ID、判定名、型、日時の比較 | `llm_watch/models.py` |
| 検証結果の検査と出力仕様 | `llm_watch/validation.py`、`schemas/judgment.schema.json` |
| 判定基準と読者向けの日本語 | `prompts/judge.txt` |
| レポート生成とREADMEへの転記 | `llm_watch/reporting.py`、`update_readme.py` |
| JSONの保存・新着候補の読み込み | `llm_watch/storage.py` |
| 通知対象の選択・送信済み状態 | `post_chatbot.py` |
| Chabot通信・本文の分割・補足情報の取得 | `llm_watch/chatbot_client.py`、`chatbot_formatter.py`、`enrichment.py` |
| 公開待ちデータの再送・Gitの同期 | `scripts/publish_reports.py`、`scripts/git_sync.py` |

## 運用上の変更

- **モデル選択**　`--model`、各CLIのモデル用環境変数、`judge_models` の該当キーの順に参照する。キーが `null` の場合はCLIにモデル指定を渡さない。旧設定の `judge_model` は該当キーがなく、設定上の既定バックエンドを使う場合だけ参照する。
- **検知**　取得開始から既読保存まで `state/detect.lock` を保持する。重複起動したプロセスは終了コード3で停止する。
- **入力異常**　検証・通知で `items.jsonl` を読む際、JSONの破損、必須項目の欠落、URLの形式不備などを検出した行は読み飛ばす。元の行を残し、標準エラーにファイル名と行番号を出す。全行が不正な場合も候補は0件になるため、運用時は警告を確認する。
- **分割投稿**　送信先が成功を返すたびに、その本文に含まれる候補だけを保存する。同じ検知回を再実行すると未送信分を処理する。送信後に応答を受け取れなかった場合や、保存前にプロセスが停止した場合は重複し得る。`--force` は送信済みの候補も対象にする。

## 継続する仕様と検討事項

- 定期検証は直近24時間から新しい順に最大5件を選ぶ。期間外の未検証候補は自動で消化されない。未検証分に検証枠を配分するかは、費用と速報性を踏まえて別途決める。
- 一部成功時だけ失敗回数を記録し、同一候補で3回に達したら自動除外する。全件失敗時は既読状態と公開済みレポートを維持する。
- CLIの実行権限とcronの起動方法は維持した。Geminiの既定の承認モードは `yolo` で、agyは `--dangerously-skip-permissions` を使う。権限を絞る際は、無人での一次情報の取得と認証が動作するか隔離環境で確認する。

## 回帰テスト

Linuxでリポジトリのルートから実行する。テストは一時Gitリポジトリとループバック用のHTTPサーバーを使う。外部の検証CLIはモックに差し替える。

```bash
python3 -m unittest discover -s tests
for script in run*.sh; do bash -n "$script" || exit 1; done
```

GitHub Actionsの `.github/workflows/test.yml` ではPython 3.12と3.14でテストする。レポート公開とREADMEだけの更新はテストの起動対象から除く。

### 今回の確認結果

変更前の58件に回帰テスト9件を追加し、Python 3.14.4で全67件が成功した。過去16回分の保存データを使い、時刻と入力を固定して変更前後のサマリー、詳細レポート、分割投稿本文、候補別の検証通知本文が一致することを確認した。

隔離した作業先で `--prepare-only` と `--dry-run --no-enrich` も確認した。実際の検証CLIによる出力の変化、外部への投稿、GitHubへの公開はこの比較の対象外とした。
