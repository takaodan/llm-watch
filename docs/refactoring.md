# 構成と回帰テスト

実行用スクリプトと `llm_watch/` は一緒に配置する。セットアップは [README](../README.md)、定期実行と復旧は [運用ガイド](operations.md) を参照。

## 変更前後のファイル構成

[分割前の構成](https://github.com/takaodan/llm-watch/tree/a5f8b7b)から起動コマンドを維持し、検証と通知の内部処理を `llm_watch/` に分けた。変更の経緯と検証記録は [PR #5](https://github.com/takaodan/llm-watch/pull/5) に残している。

| 変更前 | 現在の入口と担当 | 分割先（`llm_watch/`） |
| --- | --- | --- |
| `judge.py` | [judge.py](../judge.py) で候補選択・実行順・既読状態を管理 | [backends.py](../llm_watch/backends.py) でCLI実行、[validation.py](../llm_watch/validation.py) で結果検査、[reporting.py](../llm_watch/reporting.py) でレポート生成 |
| `post_chatbot.py` | [post_chatbot.py](../post_chatbot.py) で送信対象と送信済み状態を管理 | [enrichment.py](../llm_watch/enrichment.py) で追加取得、[chatbot_formatter.py](../llm_watch/chatbot_formatter.py) で本文生成・分割、[chatbot_client.py](../llm_watch/chatbot_client.py) で認証・投稿 |
| 各スクリプトに分散 | 検知・検証・通知で共有 | [models.py](../llm_watch/models.py) に候補ID・型・日時比較、[storage.py](../llm_watch/storage.py) に候補の読み込みと状態保存を集約 |

## データの流れ

```mermaid
flowchart TD
    D["detect.py"] --> I[("reports/items.jsonl")]
    I --> J["judge.py"]
    V["verify.py のモデル情報"] --> J
    J --> R["reports/judgments/ の検証結果"]
    J -->|手動| L["ローカルのレポートとREADME"]
    J -->|定期| Q["公開待ち情報"]
    Q --> G["publish_reports.py と git_sync.py"]
    R --> G
    G --> B["reports ブランチ"]
    B -->|GitHub Actions| U["update_readme.py"]
    U --> M["main のREADME"]
    I -->|items| P["post_chatbot.py"]
    R -->|judgments| P
    P --> C["Chabot"]
```

検知済みIDは `state/seen.json`、検証の判定と失敗回数は `state/reviewed.json` に保存する。通知は独立して実行でき、GitHubへの公開を待つ必要はない。

## 回帰テスト

リポジトリのルートから実行する。テストでは一時ディレクトリ、ローカルGitリポジトリ、ループバック用HTTPサーバーを使い、検証CLIの応答はモックで再現する。

```bash
python3 -m unittest discover -s tests
for script in run*.sh; do bash -n "$script" || exit 1; done
```

[テストCI](../.github/workflows/test.yml) の対象からMarkdownだけの変更は除外される。ルートのREADMEでは `verification-sample`、検証索引の `reports/README.md` では `verification-summary` の開始・終了コメントを維持する。手動実行とGitHub Actionsは同じ転記処理を使う。
