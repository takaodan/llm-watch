# 検証レポート

**更新：2027-01-02 10:30:50 JST**

[最新の検証](../../README.md)

## New · llm: skip split model dirs that can't be pruned

**🟡 保留** · 検証完了

### A. 更新内容と判定

ollama/ollama PR #21201（open、未マージ）。起動時に古い .ollama-split-* ディレクトリを削除できない場合、PruneSplitModelDirs がエラーを返して Serve() が終了する挙動を改め、警告ログを出して起動を続行する（blobs ディレクトリ自体の読み取り失敗は従来どおりエラー）。変更ファイルは2件（+41/-4）。

**判定理由：** \[推論\] 起動不能を回避する実用的な不具合修正だが、未マージかつレビュー・第三者による再現がないため、現時点では保留としマージ動向を追うのが適切（根拠: PR #21201 の状態が open でコメント0件）。

**評価環境：** 投稿者の確認環境: macOS（GPU・CPU型番等の詳細は未記載）。Go の llm / server テスト。バックエンド依存の変更ではない。

### B. 性能報告と再現状況

- \[事実\] 投稿者（theritikkk）によると、新しい単体テスト（変更前は失敗）、llm および server のテストを実行し、macOS で削除不能な古い分割ディレクトリを置いた状態で ollama serve が main では終了し、本変更では起動することを確認した。[出典](https://github.com/ollama/ollama/pull/21201)（取得日: 2027-01-02）
- \[事実\] 第三者による再現は未確認（PRのコメント0件、レビューコメント0件）。[出典](https://github.com/ollama/ollama/pull/21201)（取得日: 2027-01-02）

### C. 不具合・制約・注意点

- 現時点で未マージ（open）。[出典](https://github.com/ollama/ollama/pull/21201)（取得日: 2027-01-02）
- #21197 に関連する PR #21199・#21200（OLLAMA_NOPRUNE 設定時の削除スキップ）とは役割が異なり、併存・統合の可否はメンテナの判断待ち。[出典](https://github.com/ollama/ollama/pull/21201)（取得日: 2027-01-02）

### D. 未確認事項

- 収録リリース（未マージ）。
- 投稿者テストの具体的なコマンド出力と macOS の詳細環境。
- モデル固有項目（重み・ライセンス・パラメータ数・量子化版・ベンチマーク）はランタイムPRのため該当なし。

### E. 次に確認すること

マージ可否と収録リリース、および #21199・#21200 との整理状況を確認する。Linux 等での削除不能ディレクトリ時の挙動確認はマージ後に検討する。

### 出典

- [https://github.com/ollama/ollama/pull/21201](https://github.com/ollama/ollama/pull/21201) · 確認 2027-01-02T10:30:22+09:00 — state=open, merged=false, comments=0, review_comments=0, changed_files=2 (+41/-4)。PruneSplitModelDirs の削除失敗時に警告ログを出して続行する修正。macOS での投稿者検証記載あり。

## New · \[Test\]\[MRV2\] Cover CUDA graph release in the runner and draft model

**🔴 対象外** · 検証完了

### A. 更新内容と判定

vllm-project/vllm PR #79521（open、未マージ）。GPUModelRunner.release_graphs() に対する CPU テストを1件追加する（1ファイル変更、+47/-0）。本番コードの変更なし。

**判定理由：** \[推論\] 本番コードへの変更がなく、テスト追加のみのPRであり、品質・速度・メモリ・新機能・不具合修正の直接変更を伴わないため対象外とする（根拠: PR #79521 の本文に No production code changed と明記）。

**評価環境：** 投稿者の確認環境: Windows CPU（ローカル互換シム使用）。スキップされた1件のテストは CUDA または ROCm が必要。

### B. 性能報告と再現状況

- \[事実\] 投稿者（yiz-liu）によると、デバイス同期や共有プールリセットなど8箇所の呼び出しを1つずつ削除した場合に新テストがすべて検出でき、新テストは CPU 上で 0.13s で完了した。pytest 全体では 88 passed, 1 skipped, 1 warning in 21.95s。[出典](https://github.com/vllm-project/vllm/pull/79521)（取得日: 2027-01-02）
- \[事実\] 第三者による再現は未確認（PRのコメント0件、レビューコメント0件）。[出典](https://github.com/vllm-project/vllm/pull/79521)（取得日: 2027-01-02）

### C. 不具合・制約・注意点

- 現時点で未マージ（open）。本番コードの変更はない。[出典](https://github.com/vllm-project/vllm/pull/79521)（取得日: 2027-01-02）
- PR 本文で AI 支援を使用したことが明記されている。[出典](https://github.com/vllm-project/vllm/pull/79521)（取得日: 2027-01-02）

### D. 未確認事項

- 収録リリース（未マージ）。
- CUDA / ROCm 実機環境での実行結果。
- モデル固有項目はランタイムPRのため該当なし。

### E. 次に確認すること

現時点での追加対応は不要。CUDA graph 解放処理の不具合修正や仕様変更が別PRで生じた場合に確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/79521](https://github.com/vllm-project/vllm/pull/79521) · 確認 2027-01-02T10:30:22+09:00 — state=open, merged=false, comments=0, review_comments=0, changed_files=1 (+47/-0)。GPUModelRunner.release_graphs() の CPU テスト追加のみ、本番コード変更なし。

## New · llm: keep split model dirs when OLLAMA_NOPRUNE is set

**🟡 保留** · 検証完了

### A. 更新内容と判定

ollama/ollama PR #21200（open、未マージ）。OLLAMA_NOPRUNE 設定時に PruneSplitModelDirs が早期リターンし、起動時に古い .ollama-split-* ディレクトリを削除しないようにする修正（#21197 対応、2ファイル変更 +14/-0）。

**判定理由：** \[推論\] 複数サーバーでモデルディレクトリを共有する運用や読み取り専用ディレクトリで有用な修正だが、#21199 と競合しており未マージ・第三者による再現なしのため保留とする（根拠: PR #21200 の状態が open でコメント0件、PR #21199 も同じく Fixes #21197）。

**評価環境：** 投稿者の確認環境: OS・ハードウェア詳細は未記載。Go の llm・server・envconfig テストおよび一時モデルディレクトリでの ollama serve 実行。

### B. 性能報告と再現状況

- \[事実\] 投稿者（ShihTingJustin）によると、TestPruneSplitModelDirs を拡張（変更前は失敗）し、llm・server・envconfig のテストを実行した。また OLLAMA_NOPRUNE=1 で一時ディレクトリ上の ollama serve を起動し、古い分割ディレクトリが保持され、読み取り専用ディレクトリでも起動することを確認した。[出典](https://github.com/ollama/ollama/pull/21200)（取得日: 2027-01-02）
- \[事実\] 第三者による再現は未確認（PRのコメント0件、レビューコメント0件）。[出典](https://github.com/ollama/ollama/pull/21200)（取得日: 2027-01-02）

### C. 不具合・制約・注意点

- 現時点で未マージ（open）。[出典](https://github.com/ollama/ollama/pull/21200)（取得日: 2027-01-02）
- 同じ #21197 を対象とする競合PR #21199 が存在する。[出典](https://github.com/ollama/ollama/pull/21200)（取得日: 2027-01-02）

### D. 未確認事項

- 投稿者の検証 OS・詳細環境およびテストログ。
- 収録リリース（未マージ）。
- モデル固有項目はランタイムPRのため該当なし。

### E. 次に確認すること

#21199 との採否、マージ可否、収録リリースを確認する。

### 出典

- [https://github.com/ollama/ollama/pull/21200](https://github.com/ollama/ollama/pull/21200) · 確認 2027-01-02T10:30:22+09:00 — state=open, merged=false, comments=0, review_comments=0, changed_files=2 (+14/-0)。OLLAMA_NOPRUNE 設定時に PruneSplitModelDirs を早期リターンさせる修正（Fixes #21197）。

## New · \[Bugfix\]\[Core\] Unify mixed block sizes for all-local-attention models when HMA is off

**🔵 要検討** · 検証完了

### A. 更新内容と判定

vllm-project/vllm PR #79520（open、未マージ）。全アテンション層が sliding-window（または chunked-local）のモデルで KV キャッシュ量子化と --kv-cache-dtype-skip-layers を併用し、HMA が無効（--disable-hybrid-kv-cache-manager または非対応 KV コネクタによる自動無効化）の場合に起動失敗する不具合（#79402）を修正。_promote_local_kv_cache_specs で block_size を統一し、単体テストを追加。

**判定理由：** \[推論\] 特定構成で vLLM が起動不能になる不具合を解消するコア変更であり、投稿者による単体テストと GPU 実機検証が示されているため追加検討する価値がある（根拠: PR #79520 の検証結果）。ただし未マージで第三者による再現はない。

**評価環境：** 投稿者の確認環境: NVIDIA RTX 3060, PyTorch 2.14.0+cu132（base 04eaaa3 vs fix b5d9032）。単体テストおよび #79402 の5構成＋ExampleConnector 検証。

### B. 性能報告と再現状況

- \[事実\] 投稿者（hendesapolo-dotcom）の単体テスト検証では、修正前（04eaaa3）で test_unify_all_sliding_window_mixed_block_sizes が ValueError で失敗（1 failed, 9 passed, 69 deselected in 24.27s）し、修正後（b5d9032）で通過（10 passed, 69 deselected in 7.98s）した。[出典](https://github.com/vllm-project/vllm/pull/79520)（取得日: 2027-01-02）
- \[事実\] 投稿者の End-to-End GPU 再現検証（NVIDIA RTX 3060, PyTorch 2.14.0+cu132）では、修正前に起動失敗していた構成（all sliding, skip layer 0, connector / hybrid manager off）が修正後に応答し、ExampleConnector の外部保存・再読み込みも応答した。[出典](https://github.com/vllm-project/vllm/pull/79520)（取得日: 2027-01-02）
- \[事実\] 第三者による再現は未確認（PRのコメント0件、レビューコメント0件）。[出典](https://github.com/vllm-project/vllm/pull/79520)（取得日: 2027-01-02）

### C. 不具合・制約・注意点

- 現時点で未マージ（open）。[出典](https://github.com/vllm-project/vllm/pull/79520)（取得日: 2027-01-02）
- 異種ローカルマネージャが混在する場合（例: SlidingWindowManager + ChunkedLocalAttentionManager）や same_step_hits=False の場合は引き続き fail closed となる。[出典](https://github.com/vllm-project/vllm/pull/79520)（取得日: 2027-01-02）
- PR 本文で根本原因確認・テスト作成・検証に AI 支援を使用したことが明記されている。[出典](https://github.com/vllm-project/vllm/pull/79520)（取得日: 2027-01-02）

### D. 未確認事項

- 収録リリース（未マージ）。
- 他 GPU・モデル構成での再現結果とスループット・メモリ使用量への影響。
- モデル固有項目はランタイムPRのため該当なし。

### E. 次に確認すること

マージ可否・レビュー結果・収録リリースを追い、sliding-window 系モデルで KV キャッシュ量子化＋スキップ層＋非 HMA コネクタを使う場合は実機での再現確認を検討する。

### 出典

- [https://github.com/vllm-project/vllm/pull/79520](https://github.com/vllm-project/vllm/pull/79520) · 確認 2027-01-02T10:30:22+09:00 — state=open, merged=false, comments=0, review_comments=0。_promote_local_kv_cache_specs で全ローカル層時の block_size を統一する修正（Fixes #79402）。RTX 3060 での修正前後検証記載あり。

## New · server: skip split model dir pruning when OLLAMA_NOPRUNE is set

**🟡 保留** · 検証完了

### A. 更新内容と判定

ollama/ollama PR #21199（open、未マージ）。server.Serve() 内の llm.PruneSplitModelDirs(...) 呼び出しを envconfig.NoPrune() でガードする pruneSplitModelDirs ヘルパーを追加し、OLLAMA_NOPRUNE 設定時に分割モデルディレクトリの削除をスキップする修正（#21197 対応、2ファイル変更 +50/-1）。

**判定理由：** \[推論\] OLLAMA_NOPRUNE の意図に沿う不具合修正だが、#21200 と競合しており未マージ・第三者による再現なしのため保留とする（根拠: PR #21199 の状態が open でコメント0件、PR #21200 も同じく Fixes #21197）。

**評価環境：** 投稿者の確認環境: OS・ハードウェア詳細は未記載。Go による server パッケージの vet および単体テスト。

### B. 性能報告と再現状況

- \[事実\] 投稿者（shreyanshrathaur）によると、TestPruneSplitModelDirsRespectsNoPrune（変更前は失敗）を追加し、go vet ./server/... が exit 0、該当テストが PASS（0.785s）、go test ./server/... が ok（8.226s）となった。[出典](https://github.com/ollama/ollama/pull/21199)（取得日: 2027-01-02）
- \[事実\] 第三者による再現は未確認（PRのコメント0件、レビューコメント0件）。[出典](https://github.com/ollama/ollama/pull/21199)（取得日: 2027-01-02）

### C. 不具合・制約・注意点

- 現時点で未マージ（open）。[出典](https://github.com/ollama/ollama/pull/21199)（取得日: 2027-01-02）
- 同じ #21197 を対象とする競合PR #21200 が存在する。[出典](https://github.com/ollama/ollama/pull/21199)（取得日: 2027-01-02）

### D. 未確認事項

- 投稿者の検証 OS・詳細環境、および実サーバー起動での確認結果。
- 収録リリース（未マージ）。
- モデル固有項目はランタイムPRのため該当なし。

### E. 次に確認すること

#21200 との採否、マージ可否、収録リリースを確認する。

### 出典

- [https://github.com/ollama/ollama/pull/21199](https://github.com/ollama/ollama/pull/21199) · 確認 2027-01-02T10:30:22+09:00 — state=open, merged=false, comments=0, review_comments=0, changed_files=2 (+50/-1)。server.Serve() で envconfig.NoPrune() を参照し PruneSplitModelDirs をスキップする修正（Fixes #21197）。

## 検証データと実行記録

[入力データ](input.json) · [取得したメタデータ](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果（JSON）](result.json) · [実行記録](manifest.json)
