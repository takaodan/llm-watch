# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| レポート更新日時（JST） | 出典の最終確認日時（JST） | 最新の検知日時（JST） |
| --- | --- | --- |
| 2027-01-02 10:30:50 | 2027-01-02T10:30:22+09:00 | 2027-01-01T18:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 1件 | 0件 | 3件 | 1件 |

全5件のランタイムPRをGitHub APIで確認したところ、いずれも未マージ（open）で第三者による再現は未確認でした。vllm #79520 は全ローカルアテンション層構成での起動失敗を解消する修正のため「要検討」、ollama #21199・#21200・#21201 は #21197 周辺の競合・補完関係にある未マージPRのため「保留」、vllm #79521 は本番コード変更のないテスト追加のみのため「対象外」と判定しました。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [llm: skip split model dirs that can't be pruned](https://github.com/ollama/ollama/pull/21201) | ollama/ollama PR #21201（open、未マージ）。起動時に古い .ollama-split-* ディレクトリを削除できない場合、PruneSplitModelDirs がエラーを返して Serve が終了する挙動を改め、警告ログを出して起動を続行する（blob… | 🟡 保留 | 投稿者の確認環境: macOS（GPU・CPU型番等の詳細は未記載）。Go の llm / server テスト。バックエンド依存の変更ではない。 |
| New [\[Test\]\[MRV2\] Cover CUDA graph release in the runner and draft model](https://github.com/vllm-project/vllm/pull/79521) | vllm-project/vllm PR #79521（open、未マージ）。GPUModelRunner.release_graphs に対する CPU テストを1件追加する（1ファイル変更、+47/-0）。本番コードの変更なし。 | 🔴 対象外 | 投稿者の確認環境: Windows CPU（ローカル互換シム使用）。スキップされた1件のテストは CUDA または ROCm が必要。 |
| New [llm: keep split model dirs when OLLAMA_NOPRUNE is set](https://github.com/ollama/ollama/pull/21200) | ollama/ollama PR #21200（open、未マージ）。OLLAMA_NOPRUNE 設定時に PruneSplitModelDirs が早期リターンし、起動時に古い .ollama-split-* ディレクトリを削除しないようにする修正（#21197 対応、2ファ… | 🟡 保留 | 投稿者の確認環境: OS・ハードウェア詳細は未記載。Go の llm・server・envconfig テストおよび一時モデルディレクトリでの ollama serve 実行。 |
| New [\[Bugfix\]\[Core\] Unify mixed block sizes for all-local-attention models when HMA is off](https://github.com/vllm-project/vllm/pull/79520) | vllm-project/vllm PR #79520（open、未マージ）。全アテンション層が sliding-window（または chunked-local）のモデルで KV キャッシュ量子化と --kv-cache-dtype-skip-layers を併用し、HMA が… | 🔵 要検討 | 投稿者の確認環境: NVIDIA RTX 3060, PyTorch 2.14.0+cu132（base 04eaaa3 vs fix b5d9032）。単体テストおよび #79402 の5構成＋Ex… |
| New [server: skip split model dir pruning when OLLAMA_NOPRUNE is set](https://github.com/ollama/ollama/pull/21199) | ollama/ollama PR #21199（open、未マージ）。server.Serve 内の llm.PruneSplitModelDirs(...) 呼び出しを envconfig.NoPrune でガードする pruneSplitModelDirs ヘルパーを追加し、… | 🟡 保留 | 投稿者の確認環境: OS・ハードウェア詳細は未記載。Go による server パッケージの vet および単体テスト。 |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。

**[詳細レポート](judgments/2027-01-02T103002+0900-15953bfd/README.md)**

- **llm: skip split model dirs that can't be pruned：** 未確認 — 収録リリース（未マージ）。／投稿者テストの具体的なコマンド出力と macOS の詳細環境。／モデル固有項目（重み・ライセンス・パラメータ数・量子化版・ベンチマーク）はランタイムPRのため該当なし。
- **\[Test\]\[MRV2\] Cover CUDA graph release in the runner and draft model：** 未確認 — 収録リリース（未マージ）。／CUDA / ROCm 実機環境での実行結果。／モデル固有項目はランタイムPRのため該当なし。
- **llm: keep split model dirs when OLLAMA_NOPRUNE is set：** 未確認 — 投稿者の検証 OS・詳細環境およびテストログ。／収録リリース（未マージ）。／モデル固有項目はランタイムPRのため該当なし。
- **\[Bugfix\]\[Core\] Unify mixed block sizes for all-local-attention models when HMA is off：** 未確認 — 収録リリース（未マージ）。／他 GPU・モデル構成での再現結果とスループット・メモリ使用量への影響。／モデル固有項目はランタイムPRのため該当なし。
- **server: skip split model dir pruning when OLLAMA_NOPRUNE is set：** 未確認 — 投稿者の検証 OS・詳細環境、および実サーバー起動での確認結果。／収録リリース（未マージ）。／モデル固有項目はランタイムPRのため該当なし。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
| 2027-01-02 10:30 JST | 5件 | [検証レポート](judgments/2027-01-02T103002+0900-15953bfd/README.md) |
| 2026-12-30 10:30 JST | 5件 | [検証レポート](judgments/2026-12-30T103002+0900-c0a3c229/README.md) |
| 2026-12-29 10:30 JST | 5件 | [検証レポート](judgments/2026-12-29T103002+0900-fb1175a5/README.md) |
| 2026-12-28 10:30 JST | 5件 | [検証レポート](judgments/2026-12-28T103002+0900-5a020a88/README.md) |
| 2026-12-27 10:30 JST | 5件 | [検証レポート](judgments/2026-12-27T103002+0900-c2347bc0/README.md) |
| 2026-12-26 17:33 JST | 5件 | [検証レポート](judgments/2026-12-26T173314+0900-4d6e3c14/README.md) |
| 2026-12-26 10:30 JST | 5件 | [検証レポート](judgments/2026-12-26T103002+0900-6bd65fe2/README.md) |
| 2026-12-25 10:30 JST | 5件 | [検証レポート](judgments/2026-12-25T103002+0900-fc1505a6/README.md) |
| 2026-12-24 10:30 JST | 5件 | [検証レポート](judgments/2026-12-24T103002+0900-762afa5b/README.md) |
| 2026-12-23 10:30 JST | 5件 | [検証レポート](judgments/2026-12-23T103002+0900-ca453eab/README.md) |
| 2026-12-21 14:54 JST | 5件 | [検証レポート](judgments/2026-12-21T145444+0900-c3d3700e/README.md) |
| 2026-12-21 13:30 JST | 5件 | [検証レポート](judgments/2026-12-21T133039+0900-5ef4ff2a/README.md) |
| 2026-12-21 13:11 JST | 5件 | [検証レポート](judgments/2026-12-21T131133+0900-304f7f34/README.md) |
| 2026-12-21 11:42 JST | 5件 | [検証レポート](judgments/2026-12-21T114251+0900-dc38ad94/README.md) |
| 2026-12-21 10:30 JST | 5件 | [検証レポート](judgments/2026-12-21T103001+0900-0a13532e/README.md) |
| 2026-12-17 16:59 JST | 5件 | [検証レポート](judgments/2026-12-17T165949+0900-a8793cc7/README.md) |
| 2026-12-16 18:17 JST | 3件 | [検証レポート](judgments/2026-12-16T181730+0900-bbdd5775/README.md) |
| 2026-12-06 12:31 JST | 20件 | [検証レポート](judgments/2026-12-06T123143+0900-103c631d/README.md) |
| 2026-12-06 12:22 JST | 20件 | [検証レポート](judgments/2026-12-06T122252+0900-e0a066f4/README.md) |
| 2026-12-03 15:29 JST | 17件 | [検証レポート](judgments/2026-12-03T152925+0900-64434d1a/README.md) |
| 2026-12-03 15:26 JST | 2件 | [検証レポート](judgments/2026-12-03T152634+0900-1f24ad62/README.md) |
| 2026-12-03 | llama.cppのリリース2件 | [要検討2件](judgments/2026-12-03-manual-01/README.md) |
