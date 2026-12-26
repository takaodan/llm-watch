# 運用と復旧

[初回の実行手順](../README.md#ローカルで試す)に沿って準備し、リポジトリのルートで実行する。

## 検証CLIの設定

| CLI | 実行ファイルの指定 | モデルの指定 | 実行権限 |
| --- | --- | --- | --- |
| Antigravity（`agy`） | `AGY_BIN` | `AGY_MODEL` | `--dangerously-skip-permissions` でツールの許可確認を省略 |
| Codex | `CODEX_BIN` | `CODEX_MODEL` | `--sandbox read-only`、ライブWeb検索 |
| Gemini | `GEMINI_BIN` | `GEMINI_MODEL` | `GEMINI_APPROVAL_MODE` の既定値は `yolo` |

検証CLIは外部の文書を読む。許可確認を省略する場合は、実行環境からアクセスできるファイルや認証情報を必要な範囲に絞る。

- 手動実行では `--backend`、`LLM_WATCH_JUDGE_BACKEND`、[config.json](../config.json) の `judge_backend` の順に選ぶ。定期実行のスクリプトは `--backend agy` を指定する。
- モデルは `--model`、表の環境変数、`judge_models` の該当キーの順に選ぶ。`null` ならCLIの既定値を使う。旧 `judge_model` は該当キーがなく、設定上の既定CLIを使う場合だけ参照する。
- 実行ファイルは表の環境変数、`PATH` の順に探す。`agy` は最後に `~/.gemini/bin/agy` も探す。

## 定期実行と公開

このリポジトリの運用例では、JSTの0・6・12・18時に `run.sh`、10時30分に `run_judge_cron.sh` を実行する。クローン後のcron登録は手動で行う。

1. 収集時にGitHub APIの利用上限を緩和する場合は、`GITHUB_TOKEN` を環境変数に設定する。`run.sh` はホームとリポジトリ直下の `.llm-watch.env` を順に読み込む。認証情報はGitに登録しない。
2. 公開先の `origin`、Gitの著者設定、[定期実行スクリプト](../run_judge_cron.sh)のメールアドレスを確認する。cronの実行ユーザーにCLIの認証とGitのpush権限が必要。
3. 専用worktreeがなければ初回だけ次の2行で作成する。

```bash
git fetch origin reports
git worktree add --track -b reports state/reports-worktree origin/reports
```

定期検証では直近24時間の未検証候補を新しい順に最大5件選ぶ。期間外の候補は自動では消化しない。手動実行は既定で期間制限なし、最大20件。対象がなければCLIを起動しない。

公開対象は `reports` ブランチの検証索引と今回の実行結果6ファイル。[GitHub Actions](../.github/workflows/sync-readme.yml) が索引から `main` のREADMEに新着表の先頭3件までと更新日時を転記する。検証サマリー全文と履歴は `reports/README.md` に残す。

## 障害時の確認

| ログ | 確認する内容 |
| --- | --- |
| `logs/run.log` | 取得元ごとの成功・失敗、新着件数 |
| `logs/judge.log`、`logs/<実行ID>.log` | 定期検証と公開の終了コード、CLIの応答 |
| `logs/chatbot.log` | 通知の成否と投稿先 |

検証・通知で `items.jsonl` の不正な行を検出すると、行番号を標準エラーに出して処理を続ける。全行が不正でも対象は0件になるため、件数が想定より少ないときは警告も確認する。

| 定期検証の終了コード | 意味と対応 |
| --- | --- |
| 0 | 正常終了。候補なし、公開のみの再試行を含む |
| 1 | 同期・検証・公開の失敗。ログと公開待ちファイルを確認 |
| 2 | 一部成功で公開完了。詳細レポートで検証不能の候補を確認 |
| 3 | 検証または公開が実行中。先行ジョブの終了を待つ |
| 4 | 公開競合。下記の手順で復旧 |

部分成功時は失敗した候補を抽出条件に合う限り再試行し、失敗を3回連続で記録すると自動除外する。全件失敗時は前回のレポート、既読状態、失敗回数を維持する。

### 公開の復旧

`state/pending-report.json` があれば次回は検証CLIを起動せず公開を再試行する。手動で再送するには `./run_judge_cron.sh --publish-only` を実行する。

`state/publish-conflict.json` がある間は公開と新規の定期検証が停止する。

1. 競合ファイルの理由と実行IDを確認する。公開待ちファイルと専用worktreeを保全する。
2. 次のコマンドで差分を確認する。両方の履歴と今回の成果物を残して統合し、`reports` にだけ公開する。

   ```bash
   git -C state/reports-worktree status
   git -C state/reports-worktree log --oneline --left-right HEAD...origin/reports
   ```

3. リモートに今回の詳細と履歴があり、worktreeがクリーンでリモートと一致することを確認する。cronと重ならない時間に公開待ちファイル、競合ファイルの順に別名で退避し、`--publish-only` で同期を確認する。

## Chabot通知

[設定例](../.env.chatbot.example)を参考に `.env.dev` または `.env.prod` を用意する。まず送信せずに本文を確認する。

```bash
python3 post_chatbot.py --env dev --source judgments --dry-run
```

`judgments` は最新の成功・部分成功回で検証できた候補、`items` は直近の新着バッチを扱う。送信時のコマンドは `./run_chatbot.sh --env dev --source judgments`。送信済みIDは環境と投稿元ごとに分けて保存する。

分割投稿は成功した分だけ記録する。応答が途切れた場合や保存前に停止した場合は、再実行前に投稿先を確認する。`--force` は送信済みの候補も再送する。
