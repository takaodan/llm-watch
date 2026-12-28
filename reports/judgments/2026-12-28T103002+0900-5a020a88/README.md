# 検証レポート

**更新：2026-12-28 10:31:07 JST**

[最新の検証](../../README.md)

## New · b13733

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] ggml-org/llama.cpp のプレリリース b13733（2026-12-27T14:53:51Z 公開）で、PR #33975「llama : opt-in BF16 activations (`--act-type bf16`)」が収録されました（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13733), 取得日: 2026-12-28T10:30:24+09:00）。デフォルトは f32 で、オプトイン時に llama_context_params.type_act を bf16 にします。対象アーキテクチャは llama、qwen35、qwen35moe、qwen4exp に限定され、全レイヤーと KV キャッシュが CUDA デバイス上にあり、ホストメモリ上に matmul 重みがなく、compute capability 8.0 以上の GPU で全 BF16 ノードが supports_op を通る場合のみ有効になります（[出典](https://github.com/ggml-org/llama.cpp/pull/33975), 取得日: 2026-12-28T10:30:24+09:00）。

**判定理由：** \[推論\] 根拠: 上記リリースノートおよび PR #33975。投稿者による DGX Spark 上の測定で prompt 処理速度の改善が報告されているため、対象環境（CUDA 8.0 以上）での速度・出力品質の実測価値があります。ただし第三者による再現や利用者による実測は未確認のため「要実測」とします。

**評価環境：** PR #33975 の評価環境: DGX Spark, `-fa on -ub 2048`, ABBA order, `--act-type f32` → `bf16`（[出典](https://github.com/ggml-org/llama.cpp/pull/33975), 取得日: 2026-12-28T10:30:24+09:00）。リリースアセットには CPU・Vulkan・CUDA 12/13・OpenVINO・SYCL・Snapdragon 等が含まれ、ROCm 10.0（Ubuntu x64）および KleidiAI（macOS arm64）、openEuler は無効化されています。

### B. 性能報告と再現状況

- \[事実\]\[投稿者の主張\] PR #33975 本文の報告（DGX Spark, `-fa on -ub 2048`, `--act-type f32` → `bf16`）: `Llama-3.1-8B NVFP4` で `pp2048` が `6450 → 8287 (+28.5%)`、`pp8192` が `5768 → 7246 (+25.6%)`、`pp16384` が `4983 → 5989 (+20.2%)`（tg128 は本文取得先頭2000文字で途中切れのため未確認）。また `test-llama-archs` が CUDA で通過したと記載（[出典](https://github.com/ggml-org/llama.cpp/pull/33975), 取得日: 2026-12-28T10:30:24+09:00）。

### C. 不具合・制約・注意点

- \[事実\] プレリリース（`prerelease: true`）です（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13733), 取得日: 2026-12-28T10:30:24+09:00）。
- \[事実\] `-sm tensor`、MoE cache、LoRA、eval callback（imatrix、cvector-generator）、training、ホストメモリ上の matmul 重み（CPU repack、AMX、KleidiAI）、compute capability 8.0 未満の GPU では BF16 が無効になり F32 にフォールバックします（[出典](https://github.com/ggml-org/llama.cpp/pull/33975), 取得日: 2026-12-28T10:30:24+09:00）。
- \[事実\] リリースノートで macOS Apple Silicon (arm64, KleidiAI enabled)、Ubuntu x64 (ROCm 10.0)、openEuler は DISABLED です（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13733), 取得日: 2026-12-28T10:30:24+09:00）。

### D. 未確認事項

- 第三者による再現の有無は未確認。
- PR #33975 本文のベンチマーク表のうち tg128 以降の行は取得範囲（先頭2000文字）を超えたため未確認。
- モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムリリースのため該当なし。

### E. 次に確認すること

CUDA compute capability 8.0 以上の環境で `--act-type f32` と `--act-type bf16` を比較し、pp・tg 速度および出力品質の差異を実測する。あわせて PR #33975 本文の残りのベンチマーク表を確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13733](https://github.com/ggml-org/llama.cpp/releases/tag/b13733) · 確認 2026-12-28T10:30:24+09:00 — b13733 は 2026-12-27T14:53:51Z 公開の prerelease。PR #33975 の収録と各プラットフォーム向けアセット、DISABLED 項目を確認。
- [https://github.com/ggml-org/llama.cpp/pull/33975](https://github.com/ggml-org/llama.cpp/pull/33975) · 確認 2026-12-28T10:30:24+09:00 — 2026-12-27T13:44:52Z マージ済み。`--act-type f32&#124;bf16` の仕様・制限・対応アーキテクチャおよび DGX Spark 上のベンチマーク結果を確認。

## New · cmd: preserve model system prompt when saving from a parent model

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\] ollama/ollama の PR #20973「cmd: preserve model system prompt when saving from a parent model」（作成日時: 2026-12-27T14:56:53Z, state: open, merged_at: null）です。`ShowResponse.System` をセッションの `System` 上書きを変更せずに `runOptions.LoadedSystem` に記録し、セッション上書きがない状態で `/save` を `ParentModel` にリベースする際 `NewCreateRequest` で使用する変更（Fixes #8701）です（[出典](https://github.com/ollama/ollama/pull/20973), 取得日: 2026-12-28T10:30:24+09:00）。

**判定理由：** \[推論\] 根拠: 上記 PR はオープンかつ未マージでコメントも 0 件です。収録リリースがまだ存在しないため、マージ状況を追うこととし「保留」とします。

**評価環境：** 該当なし（未マージPR。本文に特定ハードウェア・バックエンドの評価条件の記載なし）。

### B. 性能報告と再現状況

- \[事実\]\[投稿者の主張\] Fixes #8701 として、親モデルから `/save` した際にモデルの system prompt を保持する修正であると説明されています（[出典](https://github.com/ollama/ollama/pull/20973), 取得日: 2026-12-28T10:30:24+09:00）。

### C. 不具合・制約・注意点

- \[事実\] 未マージ（`state: open`, `merged_at: null`）であり、コメント数は 0 件です（[出典](https://github.com/ollama/ollama/pull/20973), 取得日: 2026-12-28T10:30:24+09:00）。

### D. 未確認事項

- マージ可否・収録予定リリースは未確認。
- 第三者による再現の有無は未確認。
- モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムPRのため該当なし。

### E. 次に確認すること

PR #20973 のレビュー・マージ状況および収録リリースを確認する。

### 出典

- [https://github.com/ollama/ollama/pull/20973](https://github.com/ollama/ollama/pull/20973) · 確認 2026-12-28T10:30:24+09:00 — PR #20973 が open・未マージで、Fixes #8701 の `runOptions.LoadedSystem` による system prompt 保持修正であることを確認。

## New · server: preserve numeric tool arguments from local model parsers

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\] ollama/ollama の PR #20970「server: preserve numeric tool arguments from local model parsers」（作成日時: 2026-12-27T14:41:07Z, state: open, merged_at: null）です。ローカルツールコールで `{"id":9007199254740993}` が `{"id":9007199254740992}` のように精度劣化しうる不具合に対し、ローカルの chat/generate ハンドラで `toolargs.KeepNumbers` を使い、template パーサーでは `Decoder.UseNumber` を使う修正です（#18942 の Go クライアントデコーダーは未変更）（[出典](https://github.com/ollama/ollama/pull/20970), 取得日: 2026-12-28T10:30:24+09:00）。

**判定理由：** \[推論\] 根拠: 上記 PR はオープンかつ未マージでコメントも 0 件です。数値 ID を扱うツール呼び出しの正しさに直結する重要な修正候補ですが、未マージかつ収録リリース未定のため「保留」とします。

**評価環境：** 投稿者が PR 本文に記載したテストコマンド: `go test -count=1 ./server ./api ./model/parsers ./middleware ./openai ./anthropic ./tools` および `go test -race -count=1 ./tools ./server -run '^Test(FindArguments&#124;Parser&#124;LocalToolCallNumbers&#124;ChatHandlerFallbackParserKeepsTextAndToolCalls)$'`（ハードウェア条件は未記載）。

### B. 性能報告と再現状況

- \[事実\]\[投稿者の主張\] `TestLocalToolCallNumbers` が `/api/chat` と `/api/generate`（streaming on/off）でモック Qwen3 応答の HTTP レスポンスバイト列を検査し、`TestFindArguments` が両引数形式・ネスト値・不正入力をカバーすると記載されています（[出典](https://github.com/ollama/ollama/pull/20970), 取得日: 2026-12-28T10:30:24+09:00）。

### C. 不具合・制約・注意点

- \[事実\] 未マージ（`state: open`, `merged_at: null`）であり、コメント数は 0 件です（[出典](https://github.com/ollama/ollama/pull/20970), 取得日: 2026-12-28T10:30:24+09:00）。
- \[事実\] #18942 の Go クライアントデコーダーは変更対象外です（[出典](https://github.com/ollama/ollama/pull/20970), 取得日: 2026-12-28T10:30:24+09:00）。

### D. 未確認事項

- マージ可否・収録予定リリースは未確認。
- 第三者による再現の有無は未確認。
- モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムPRのため該当なし。

### E. 次に確認すること

PR #20970 のレビュー・マージ状況および収録リリースを確認する。

### 出典

- [https://github.com/ollama/ollama/pull/20970](https://github.com/ollama/ollama/pull/20970) · 確認 2026-12-28T10:30:24+09:00 — PR #20970 が open・未マージで、ローカルツール引数の数値精度を `toolargs.KeepNumbers` と `Decoder.UseNumber` で保持する修正であることを確認。

## New · b13732

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] ggml-org/llama.cpp のプレリリース b13732（2026-12-27T14:31:58Z 公開）で、PR #36014「CUDA: add mul_mat kernels for skinny matrices at few columns」が収録されました（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13732), 取得日: 2026-12-28T10:30:24+09:00）。NVIDIA GPU 向けに BF16 重みの 1 列向け `gemv16` カーネルと、F32/F16/BF16 の最大 256 行・2〜16 列向け `small-M` カーネルを追加しています。src1/dst は F32 または BF16 に対応し、HIP および MUSA ではコンパイル除外されます（[出典](https://github.com/ggml-org/llama.cpp/pull/36014), 取得日: 2026-12-28T10:30:24+09:00）。

**判定理由：** \[推論\] 根拠: 上記リリースノートおよび PR #36014。Qwen4-35B-A3B 等のハイブリッドモデルの decode で 1.02〜1.03 倍の改善が投稿者から報告されており、NVIDIA GPU 利用環境では追加検討する価値があるため「要検討」とします。

**評価環境：** PR #36014 の評価環境: RTX PRO 6000 Blackwell (CUDA 13.4), `llama-batched-bench -m &lt;model&gt; -ngl 99 -fa on -kvu -c 52000 -b 8192 -ub 8192 -npp 3000 -ntg 65 -npl 1,4,8,16`, 3 interleaved rounds の中央値（[出典](https://github.com/ggml-org/llama.cpp/pull/36014), 取得日: 2026-12-28T10:30:24+09:00）。

### B. 性能報告と再現状況

- \[事実\]\[投稿者の主張\] PR #36014 本文の decode t/s 報告（RTX PRO 6000 Blackwell, CUDA 13.4, master → PR）: `Qwen4-35B-A3B NVFP4` で seq 1: `160.8 → 165.7 (1.03)`, seq 4: `441.6 → 455.4 (1.03)`, seq 8: `697.1 → 718.9 (1.03)`, seq 16: `1076.7 → 1112.0 (1.03)`。`Qwen4-35B-A3B Q4_K_M` で seq 1: `205.2 → 210.3 (1.02)`, seq 4: `571.8 → 590.7 (1.03)`, seq 8: `916.4 → 930.4 (1.02)`, seq 16: `1393.3 → 1431.2 (1.03)`（[出典](https://github.com/ggml-org/llama.cpp/pull/36014), 取得日: 2026-12-28T10:30:24+09:00）。

### C. 不具合・制約・注意点

- \[事実\] プレリリース（`prerelease: true`）です（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13732), 取得日: 2026-12-28T10:30:24+09:00）。
- \[事実\] NVIDIA GPU 専用であり、HIP および MUSA ではコンパイル除外されます（[出典](https://github.com/ggml-org/llama.cpp/pull/36014), 取得日: 2026-12-28T10:30:24+09:00）。
- \[事実\] リリースノートで macOS Apple Silicon (arm64, KleidiAI enabled)、Ubuntu x64 (ROCm 10.0)、openEuler は DISABLED です（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13732), 取得日: 2026-12-28T10:30:24+09:00）。

### D. 未確認事項

- 第三者による再現の有無は未確認。
- PR #36014 本文の BF16 行列を含まないモデル2件の比較表は取得範囲（先頭2000文字）を超えたため未確認。
- モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムリリースのため該当なし。

### E. 次に確認すること

NVIDIA GPU を用いる対象モデル（特に Qwen4-35B-A3B 系）で性能改善を確認する価値があるか検討する。あわせて PR #36014 本文の非 BF16 モデルの比較結果を確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13732](https://github.com/ggml-org/llama.cpp/releases/tag/b13732) · 確認 2026-12-28T10:30:24+09:00 — b13732 は 2026-12-27T14:31:58Z 公開の prerelease。PR #36014（gemv16, small-M）の収録と各プラットフォーム向けアセットを確認。
- [https://github.com/ggml-org/llama.cpp/pull/36014](https://github.com/ggml-org/llama.cpp/pull/36014) · 確認 2026-12-28T10:30:24+09:00 — 2026-12-27T13:40:24Z マージ済み。NVIDIA GPU 向けカーネルの仕様と RTX PRO 6000 Blackwell (CUDA 13.4) での `llama-batched-bench` 結果を確認。

## New · model/parsers: match multiline FunctionGemma tool arguments

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\] ollama/ollama の PR #20969「model/parsers: match multiline FunctionGemma tool arguments」（作成日時: 2026-12-27T14:38:22Z, state: open, merged_at: null）です。ツール引数内の改行によって途中の閉じ括弧で切り詰められ `parseValue` が panic するのを防ぐため、`functionGemmaCallRegex` に dotall（`(?s)`）を有効化する修正（Fixes #20447）です（[出典](https://github.com/ollama/ollama/pull/20969), 取得日: 2026-12-28T10:30:24+09:00）。

**判定理由：** \[推論\] 根拠: 上記 PR はオープンかつ未マージでコメントも 0 件です。収録リリースがまだ存在しないため、マージ状況を追うこととし「保留」とします。

**評価環境：** 該当なし（未マージPR。本文に特定ハードウェア・バックエンドの評価条件の記載なし）。

### B. 性能報告と再現状況

- \[事実\]\[投稿者の主張\] Fixes #20447 として、`functionGemmaCallRegex` で `(?s)` を有効化し、FunctionGemma の複数行ツール引数による `parseValue` の panic を防ぐ修正であると説明されています（[出典](https://github.com/ollama/ollama/pull/20969), 取得日: 2026-12-28T10:30:24+09:00）。

### C. 不具合・制約・注意点

- \[事実\] 未マージ（`state: open`, `merged_at: null`）であり、コメント数は 0 件です（[出典](https://github.com/ollama/ollama/pull/20969), 取得日: 2026-12-28T10:30:24+09:00）。

### D. 未確認事項

- マージ可否・収録予定リリースは未確認。
- 第三者による再現の有無は未確認。
- モデル固有項目（重み公開・ライセンス・パラメータ数・量子化版）はランタイムPRのため該当なし。

### E. 次に確認すること

PR #20969 のレビュー・マージ状況および収録リリースを確認する。

### 出典

- [https://github.com/ollama/ollama/pull/20969](https://github.com/ollama/ollama/pull/20969) · 確認 2026-12-28T10:30:24+09:00 — PR #20969 が open・未マージで、Fixes #20447 の `functionGemmaCallRegex` dotall 有効化修正であることを確認。

## 検証データと実行記録

[入力データ](input.json) · [取得したメタデータ](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果（JSON）](result.json) · [実行記録](manifest.json)
