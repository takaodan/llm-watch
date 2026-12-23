# 検証レポート

**更新：2026-12-23 10:31:19 JST**

[最新の検証](../../README.md)

## New · model/parsers: repair Gemma 4 tool calls with a trailing extra string delimiter

**🔵 要検討** · 検証完了

### A. 更新内容と判定

Gemma 4のツール呼び出しパース時に、末尾の閉じ括弧直前に余分な`&lt;&#124;"&#124;&gt;`文字列区切りが出力された場合、単一の余分な`&lt;&#124;"&#124;&gt;`を削除してJSON変換・アンマーシャルを試みる狭い修復候補`repairGemma4TrailingExtraStringDelimiter`を`gemma4RepairCandidates`に追加するPR（#20578の修正）。2ファイル追加123行・削除0行。2026-12-23T10:30:58+09:00時点でopen（未マージ）。

**判定理由：** \[事実\] Gemma 4がツール呼び出し末尾に余分な`&lt;&#124;"&#124;&gt;`を出力する問題（#20578）に対する修正PRであり、既存の不足区切り修復ではさらに`&lt;&#124;"&#124;&gt;`を追加してパース失敗する不具合に対処している。出典: [出典](https://github.com/ollama/ollama/pull/20794)。\[推論\] ツール呼び出しの信頼性に直結する不具合修正であるため追加検討・追跡の価値がある。ただし未マージであり独立再現も未確認。

**評価環境：** 対象ランタイム: ollama/ollama（Go）。パーサー単体テスト（go test / go vet / go build）。GPU/実モデル推論環境はPR本文に記載なし。

### B. 性能報告と再現状況

- \[事実\] 投稿者の主張: `go test -v ./model/parsers/...`、`go vet ./model/parsers/...`、`go build .`が通過したと記載（新テスト`TestGemma4Parser_RepairsTrailingExtraStringDelimiter`が修正前失敗・修正後通過）。独立再現なし。出典: [出典](https://github.com/ollama/ollama/pull/20794)

### C. 負の情報

- \[事実\] 2026-12-23T10:30:58+09:00時点で未マージ（state=open, merged=false）。コメント0件。出典: [出典](https://github.com/ollama/ollama/pull/20794)

### D. 未確認事項

- 収録リリース・マージ時期（未マージ）。
- 実モデル（Gemma 4）を用いたエンドツーエンドのツール呼び出し検証結果。
- 第三者による独立再現。
- モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。

### E. 次の確認

PRのレビュー・マージおよび収録リリースを確認し、Gemma 4のツール呼び出し利用時の不具合解消を追跡する。

### 出典

- [https://github.com/ollama/ollama/pull/20794](https://github.com/ollama/ollama/pull/20794) · 確認 2026-12-23T10:30:58+09:00 — state=open, merged=false, draft=false, additions=123, deletions=0, changed_files=2, comments=0。Gemma 4の余分な末尾`&lt;&#124;"&#124;&gt;`を除去する`repairGemma4TrailingExtraStringDelimiter`を追加し、#20578を修正。

## New · model/parsers: preserve large integer tool arguments in DeepSeek V4.1

**🔵 要検討** · 検証完了

### A. 更新内容と判定

DeepSeek V4.1のツール呼び出しで`lookup(id=9007199254740993)`等の大きな整数引数が`float64`経由で丸められる問題（#20452）に対し、Inkling 2の変換ヘルパーをDeepSeekと共有して大きな整数リテラルを正確に保持するPR。4ファイル追加90行・削除23行。2026-12-23T10:30:58+09:00時点でopen（未マージ）。

**判定理由：** \[事実\] 64ビット整数ID等のツール引数が異なるレコードの同一IDへ丸められる実害のある不具合（#20452）に対する修正PRである。出典: [出典](https://github.com/ollama/ollama/pull/20801)。\[推論\] ツール連携時のデータ整合性に関わる修正のため追跡・検討の価値があるが、未マージかつ独立再現未確認。

**評価環境：** 対象ランタイム: ollama/ollama（Go）。固定DSML出力とPythonの整数デコーダ、および`go test -count=1 -race ./model/parsers ./api`による検証。実モデル推論は未実施。

### B. 性能報告と再現状況

- \[事実\] 投稿者の主張: 固定モデル出力を用いたテストで、修正前は`9007199254740993`と`18446744073709551615`が丸められ、修正後は正確に保持された。フォークのランナーで`go test -count=1 -race ./model/parsers ./api`と`go vet ./model/parsers ./api`が通過（実モデル推論は未実施）。独立再現なし。出典: [出典](https://github.com/ollama/ollama/pull/20801)

### C. 負の情報

- \[事実\] 2026-12-23T10:30:58+09:00時点で未マージ（state=open, merged=false）。コメント0件。出典: [出典](https://github.com/ollama/ollama/pull/20801)
- \[事実\] 本PRはパーサーのシリアライズ出力を修正するのみで、レスポンスをGo API型へデコードし直す際の丸め問題は#18941で別管理されている。出典: [出典](https://github.com/ollama/ollama/pull/20801)
- \[事実\] AI支援（OpenAI Codex）を使用して実装・テスト・自動レビューを行ったと記載。出典: [出典](https://github.com/ollama/ollama/pull/20801)

### D. 未確認事項

- 収録リリース・マージ時期（未マージ）。
- 実モデル推論での動作確認。
- 第三者による独立再現。
- モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。

### E. 次の確認

PRのレビュー・マージ状況および収録リリース、関連Issue #18941の動向を確認する。

### 出典

- [https://github.com/ollama/ollama/pull/20801](https://github.com/ollama/ollama/pull/20801) · 確認 2026-12-23T10:30:58+09:00 — state=open, merged=false, draft=false, additions=90, deletions=23, changed_files=4, comments=0。DeepSeek V4.1の大きな整数ツール引数をInkling 2のヘルパー共有により保持し、#20452を修正。

## New · \[CI\] Adjust the Mooncake seeding time limit and disable model share test autotuning

**🔴 対象外** · 検証完了

### A. 更新内容と判定

CIテスト`test_d2d_weight_seeding_cross_host`（Mooncake TCP、B200）のタイムアウト上限を10秒から30秒に引き上げ、`test_engine_model_share_e2e`でFlashInfer autotuningの無効化を`DSV41_CASE`から共通引数へ移動するPR。1ファイル追加3行・削除3行。2026-12-22T15:43:57Zにマージ済み。

**判定理由：** \[事実\] 変更対象はCIテスト1ファイル（3行追加・3行削除）のみで、ランタイム本体の機能・性能・不具合修正を含まず、2026-12-22T15:43:57Zにマージ済み。出典: [出典](https://github.com/vllm-project/vllm/pull/76874)。\[推論\] 推論品質・速度・メモリ・新機能・ユーザー向け不具合修正のいずれにも該当しないため対象外とする。

**評価環境：** CI環境: vLLM mainブランチ B200ジョブ（Mooncake TCP）、および検証環境 Python 3.12.3 / Linux aarch64 / GB200 / Mooncake 0.3.14。出典: [出典](https://github.com/vllm-project/vllm/pull/76874)

### B. 性能報告と再現状況

- \[事実\] 投稿者の主張: B200 CIジョブ33件中5件で10秒アサーションに失敗していた。境界値確認（29.99秒は通過、30.00秒は拒否）と`EngineArgs`での`enable_flashinfer_autotune=False`解決を確認、`pre-commit run`が通過。GPU検証は最初のSlurm割当でCUDAが見えず`4 skipped`、2回目の実行はPR本文時点で保留と記載。出典: [出典](https://github.com/vllm-project/vllm/pull/76874)

### C. 負の情報

- \[事実\] トレードオフとして10〜30秒の範囲の遅延では当該テストが失敗しなくなると記載。出典: [出典](https://github.com/vllm-project/vllm/pull/76874)
- \[事実\] AI支援を調査・実装・検証に使用したと記載。出典: [出典](https://github.com/vllm-project/vllm/pull/76874)

### D. 未確認事項

- 収録リリース番号（未確認）。
- PR本文で保留とされた2回目のGB200 GPU検証結果。
- モデル重み・ライセンス等のモデル固有項目はCI PRのため該当なし。

### E. 次の確認

追加対応なし（CIテスト設定のみの変更のため監視対象外）。

### 出典

- [https://github.com/vllm-project/vllm/pull/76874](https://github.com/vllm-project/vllm/pull/76874) · 確認 2026-12-23T10:30:58+09:00 — state=closed, merged=true, merged_at=2026-12-22T15:43:57Z, additions=3, deletions=3, changed_files=1, labels=\['mooncake'\]。CIテストの閾値変更とautotuning無効化の共通化のみ。

## New · \[Bugfix\]\[Model Loader\] Reject incomplete checkpoints in the Run:ai streamer

**🔵 要検討** · 検証完了

### A. 更新内容と判定

vLLMのRun:ai model streamerローダーで、重みやインデックス記載シャードが欠損した不完全なチェックポイントを拒否する修正PR（#75730）。4ファイル追加66行・削除3行。2026-12-23T10:30:58+09:00時点でopen（未マージ）。

**判定理由：** \[事実\] 不完全なチェックポイントをサイレントに読み込んで不正出力を返す不具合（#75730）に対し、`auto`ローダーと同等の検証エラーを送出するよう修正するPR。出典: [出典](https://github.com/vllm-project/vllm/pull/76875)。\[推論\] サイレントな破損モデル読み込みを防ぐ信頼性上の重要な修正であるため検討価値が高い。ただし未マージかつ`secondary_weights`モデルへの影響が未実行である点に注意が必要。

**評価環境：** 対象ランタイム: vLLM（Run:ai streamerローダー）。投稿者の検証環境: RTX 3090、Python 3.14、モデル`Qwen/Qwen3-0.6B`（一部欠損）。CIではAMD Model Executorジョブのみ当該ファイルを選択。

### B. 性能報告と再現状況

- \[事実\] 投稿者の主張: `Qwen/Qwen3-0.6B`の一部を削除した検証（RTX 3090、Python 3.14）で、`main`（`747ad5ee65`）では`runai_streamer`が読み込みに成功して不正出力を返したのに対し、本PRでは`model.norm.weight`欠損で`ValueError`、インデックス記載シャード欠損で`FileNotFoundError`を送出。`pytest tests/model_executor/model_loader/runai_streamer_loader/test_runai_model_streamer_loader.py`は58 passed, 1 skipped, 1 warning（211.87s）。独立再現なし。出典: [出典](https://github.com/vllm-project/vllm/pull/76875)

### C. 負の情報

- \[事実\] 2026-12-23T10:30:58+09:00時点で未マージ（state=open, merged=false）。出典: [出典](https://github.com/vllm-project/vllm/pull/76875)
- \[事実\] オブジェクトストレージはインデックス照合の対象外。また`secondary_weights`で追加ファイルを読み込むモデル（例: Ultravox、Kimi-Audio）は、Run:aiローダーがそれらを読まないため起動時に失敗する見込みと記載（コード読解ベースで未実行）。出典: [出典](https://github.com/vllm-project/vllm/pull/76875)
- \[事実\] AI支援（Claude / Claude Code）を使用して作成されたと記載。出典: [出典](https://github.com/vllm-project/vllm/pull/76875)

### D. 未確認事項

- 収録リリース・マージ時期（未マージ）。
- オブジェクトストレージ利用時および`secondary_weights`利用モデル（Ultravox、Kimi-Audio等）での実動確認。
- 第三者による独立再現。
- モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。

### E. 次の確認

PRのレビュー・マージ状況および`secondary_weights`利用モデルへの影響確認、収録リリースを追跡する。

### 出典

- [https://github.com/vllm-project/vllm/pull/76875](https://github.com/vllm-project/vllm/pull/76875) · 確認 2026-12-23T10:30:58+09:00 — state=open, merged=false, draft=false, additions=66, deletions=3, changed_files=4, labels=\['bug', 'documentation'\]。Run:ai streamerで不完全なチェックポイントを拒否する修正（#75730）。

## New · ggml-cuda: add Q4_F DP4A and Tensor Core support

**🟢 要実測** · 検証完了

### A. 更新内容と判定

ggml-cudaに新量子化形式`Q4_F`のDP4A MMVQ/MMQおよび融合アンパック付きVolta W4A16 Tensor Coreカーネルを追加するDraft PR。PR #35521依存。57ファイル追加2669行・削除28行。2026-12-23T10:30:58+09:00時点でopen（Draft・未マージ）。

**判定理由：** \[事実\] 投稿者のV100マイクロベンチマークでQ4_FがM=64で145.02µsとQ4_0（325.03µs）やQ4_K（328.67µs）より高速な値を報告している一方、フルモデルベンチマークや新アーキテクチャの検証は未完了でDraft状態である。出典: [出典](https://github.com/ggml-org/llama.cpp/pull/35531)。\[推論\] 量子化カーネル性能の向上が期待できる候補だが、単体のマイクロベンチマークのみであり実モデル性能・他アーキテクチャでの動作を実測する必要がある。

**評価環境：** 対象ランタイム・バックエンド: ggml-org/llama.cpp（CUDA / SM61・SM70）。投稿者のベンチマーク環境: V100 SXM2 @1Ghz（N=4096, K=4096、マイクロベンチマーク）。

### B. 性能報告と再現状況

- \[事実\] 投稿者の主張: V100 SXM2 @1Ghz（N=4096, K=4096、単位µs）で、M=1はQ4_0 24.58 / Q4_K 25.63 / Q4_F 21.76、M=64はQ4_0 325.03 / Q4_K 328.67 / Q4_F 145.02、M=128はQ4_0 321.46 / Q4_K 324.83 / Q4_F 195.56、M=256はQ4_0 357.37 / Q4_K 359.93 / Q4_F 312.37。CUDA MUL_MAT/MUL_MAT_IDテスト4952件通過、SM61およびSM70でQ4_Fバックエンドテスト通過。独立再現なし。出典: [出典](https://github.com/ggml-org/llama.cpp/pull/35531)

### C. 負の情報

- \[事実\] 2026-12-23T10:30:58+09:00時点でDraftかつ未マージ（state=open, draft=true, merged=false）。PR #35521に依存し、マージ後にオープン予定と記載。出典: [出典](https://github.com/ggml-org/llama.cpp/pull/35531)
- \[事実\] 主にVolta向けに開発・調整されており、新しいGPUアーキテクチャは未テスト。W4A16はFP16の範囲制限を継承する。フルモデルのベンチマークは未実施（pending）と記載。出典: [出典](https://github.com/ggml-org/llama.cpp/pull/35531)
- \[事実\] AI支援（OpenAI Codex）を実装・テスト・ベンチマークに使用したと記載。出典: [出典](https://github.com/ggml-org/llama.cpp/pull/35531)

### D. 未確認事項

- 依存PR #35521のマージ状況および本PRの収録リリース（未マージ）。
- フルモデルでの推論速度・品質（perplexity等）ベンチマーク。
- Volta（SM70）・SM61以外の新しいGPUアーキテクチャでの動作と性能。
- 第三者による独立再現。
- モデル重み・ライセンス等のモデル固有項目はランタイムPRのため該当なし。

### E. 次の確認

依存PR #35521のマージと本PRの正式オープン・マージを待って、フルモデルでの推論速度・品質および新世代GPUアーキテクチャでの動作を実測・確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/35531](https://github.com/ggml-org/llama.cpp/pull/35531) · 確認 2026-12-23T10:30:58+09:00 — state=open, draft=true, merged=false, additions=2669, deletions=28, changed_files=57。PR #35521依存。ggml-cudaにQ4_F DP4A MMVQ/MMQおよびVolta W4A16 Tensor Coreカーネルを追加し、V100 SXM2 @1Ghzのマイクロベンチマーク値を記載。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
