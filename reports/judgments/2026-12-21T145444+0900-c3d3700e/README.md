# 検証レポート

**更新：2026-12-21 14:55:59 JST**

[最新の検証](../../README.md)

## New · b13552

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] PR #34965「hexagon: utilize a ggml toolchain manifest」を収録した ggml-org/llama.cpp プレリリース（b13552、2026-12-20T20:14:44Z公開）。Hexagon SDKおよびAndroidコンテナ選択を統合ggmlバックエンド側のmanifestで管理し、セットアップツール・ビルドスクリプト・直接CMakeビルド間でメタデータ検出とコンパイラ検証を共有する。OpenCLのみビルドのHexagon非依存化、SDK不要のHexagon stubビルド維持、Linuxビルドのmanifest検証を含む。（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13552), [出典](https://github.com/ggml-org/llama.cpp/pull/34965)）

**判定理由：** \[推論\] 推論カーネルや性能数値の直接変更ではなく、Hexagon/Snapdragon向けビルド・ツールチェーン管理の整理が主であるため、要実測ではなく要検討と判定した。\[事実\] PR #34965は2026-12-20T18:41:11Zにマージされ、b13552に収録されている。

**評価環境：** Android release build/install、共有manifestチェック、HTP ADD correctness 31/31 filtered cases against CPU（PR #34965本文ではWindowsおよびLinux validationも通過と記載）。

### B. 性能報告と再現状況

- 投稿者の主張（kurquhar）: Android release build/installおよび共有manifestチェックが通過し、HTP ADD correctnessがCPU比較で31/31 filtered cases通過した（[出典](https://github.com/ggml-org/llama.cpp/pull/34965)）。
- 独立再現: 未確認（独立した第三者ソースは未調査）。

### C. 負の情報

- リリースノート記載では「Native Windows validation is pending」とされており、PR本文の「Windows and Linux validation pass, too.」と記述に差異がある（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13552), [出典](https://github.com/ggml-org/llama.cpp/pull/34965)）。
- リリースアセットで macOS Apple Silicon (KleidiAI enabled)、Ubuntu x64 (ROCm 10.0)、openEuler が DISABLED になっている（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13552)）。

### D. 未確認事項

- 推論性能（tok/s、メモリ使用量）への影響は未記載。
- Native Windows検証の最新完了状況の詳細。
- 独立再現の有無は未確認。

### E. 次の確認

Snapdragon / Hexagonバックエンドをビルド・運用する場合は、manifest共有化後のAndroid/Linux/Windowsビルド手順とCI結果を確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13552](https://github.com/ggml-org/llama.cpp/releases/tag/b13552) · 確認 2026-12-21T14:55:04+09:00 — b13552がprerelease=trueで2026-12-20T20:14:44Zに公開され、PR #34965を収録していること、アセット一覧にDISABLED項目があることを確認。
- [https://github.com/ggml-org/llama.cpp/pull/34965](https://github.com/ggml-org/llama.cpp/pull/34965) · 確認 2026-12-21T14:55:08+09:00 — PR #34965が2026-12-20T18:41:11Zにマージ済みであること、変更概要および投稿者テスト報告を確認。

## New · b13554

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] PR #30184「opencl: fuse the residual add into the following rms_norm * w」を収録した ggml-org/llama.cpp プレリリース（b13554、2026-12-20T20:33:01Z公開）。Transformerブロックのpre-norm（add(residual) -&gt; rms_norm -&gt; mul(w)）を1カーネルに融合し、1層あたり2ディスパッチを削減する。GGML_OPENCL_FUSE_ADD_RMS=0 で無効化、GGML_OPENCL_FUSE_DEBUG=1 でログ出力可能。（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13554), [出典](https://github.com/ggml-org/llama.cpp/pull/30184)）

**判定理由：** \[推論\] OpenCL (Adreno) バックエンドで複数のモデルに対して明確なdecode速度向上が投稿者測定として報告されており、対象ハードウェアでの実測・回帰確認の価値が高いため要実測と判定した。\[事実\] PR #30184は2026-12-20T19:12:43Zにマージされ、b13554に収録されている。

**評価環境：** Adreno 840（llama-bench -fa 1 -p 0 -n 128 -r 2、tg t/s、master a96a04da02 比較、3 interleaved rounds min/median/max）、Adreno X2-90（llama-bench -fa 1 -p 512 -n 128 -r 3）。

### B. 性能報告と再現状況

- 投稿者の測定（wanghqc、Adreno 840）: Qwen3-30B-A3B Q4_0 tg t/s が 13.21 / 13.37 / 13.61 -&gt; 14.53 / 14.58 / 14.71 (+9.1%)、Qwen3.5-0.8B Q4_K_M が 29.44 / 29.93 / 30.80 -&gt; 31.99 / 33.02 / 33.70 (+10.3%)、granite-3.0-3b-a800m Q4_K_M が 23.28 / 23.79 / 23.85 -&gt; 25.37 / 25.73 / 26.28 (+8.2%)、Llama-3.2-3B-Instruct Q4_0（パターン非該当）は 18.62 / 18.70 / 18.77 -&gt; 16.85 / 18.67 / 18.72（flat）（[出典](https://github.com/ggml-org/llama.cpp/pull/30184)）。
- 投稿者の測定（wanghqc、Adreno X2-90）: Llama-3.2-3B-Instruct Q4_0 の pp512 が 1552 / 1554 / 1558 -&gt; 1572 / 1573 / 1578 (+1.2%)（[出典](https://github.com/ggml-org/llama.cpp/pull/30184)）。
- 独立再現: 未確認（独立した第三者ソースは未調査）。

### C. 負の情報

- リリースノート要約では「Adreno 840 decode +10% on Qwen3-30B-A3B, +8% on Qwen3.5-0.8B」とあるが、PR本文の表では Qwen3-30B-A3B が +9.1%、Qwen3.5-0.8B が +10.3% と数値・モデル対応に差異がある（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13554), [出典](https://github.com/ggml-org/llama.cpp/pull/30184)）。
- リリースアセットで macOS Apple Silicon (KleidiAI enabled)、Ubuntu x64 (ROCm 10.0)、openEuler が DISABLED になっている（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13554)）。

### D. 未確認事項

- Adreno X2-90のtg128比較結果の完全な数値（取得範囲で一部省略）。
- 出力品質・精度検証の数値。
- 独立再現の有無は未確認。

### E. 次の確認

OpenCL (Adreno) 環境で GGML_OPENCL_FUSE_ADD_RMS=0 とデフォルト設定を比較し、decode/prefill速度および出力品質を実測する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13554](https://github.com/ggml-org/llama.cpp/releases/tag/b13554) · 確認 2026-12-21T14:55:04+09:00 — b13554がprerelease=trueで2026-12-20T20:33:01Zに公開され、PR #30184を収録していることを確認。
- [https://github.com/ggml-org/llama.cpp/pull/30184](https://github.com/ggml-org/llama.cpp/pull/30184) · 確認 2026-12-21T14:55:09+09:00 — PR #30184が2026-12-20T19:12:43Zにマージ済みであること、Adreno 840およびAdreno X2-90での投稿者ベンチマーク表を確認。

## New · b13555

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] PR #30555「opencl: treat Adreno 850 with an unparsed compiler version as E17」を収録した ggml-org/llama.cpp プレリリース（b13555、2026-12-20T20:51:28Z公開）。新しいAdreno 850ドライバがコンパイラバージョンを changelist 形式（"OpenCL 3.0 QUALCOMM build: 900.0 Compiler 7327125/3"）で返す際に get_adreno_cl_compiler_version() が解析できず E031 へフォールバックし、kernel_mul_mat_q4_0_f32_1d_8x_flat が未ビルドのままディスパッチされて q4_0 MUL_MAT (n &gt; 2) がアボート（clSetKernelArg error -48）する不具合を修正。未解析の850をE17として扱う。（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13555), [出典](https://github.com/ggml-org/llama.cpp/pull/30555)）

**判定理由：** \[推論\] 新ドライバ環境でのアボート不具合を解消する重要な修正だが、一般的な性能改善ベンチマークは含まれないため要検討と判定した。\[事実\] PR #30555は2026-12-20T19:13:09Zにマージされ、b13555に収録されている。

**評価環境：** OpenCLバックエンド、新しいAdreno 850ドライバ（OpenCL 3.0 QUALCOMM build: 900.0 Compiler 7327125/3）。

### B. 性能報告と再現状況

- 投稿者の主張（wanghqc）: 未解析のコンパイラバージョン文字列を返すAdreno 850は同じコンパイラファミリのため、E17として扱うことで q4_0 MUL_MAT (n &gt; 2) のアボート（clSetKernelArg error -48）を回避する（[出典](https://github.com/ggml-org/llama.cpp/pull/30555)）。
- 独立再現: 未確認（独立した第三者ソースは未調査）。

### C. 負の情報

- 修正前は該当ドライバのAdreno 850で q4_0 MUL_MAT (n &gt; 2) が clSetKernelArg error -48 でアボートしていた（[出典](https://github.com/ggml-org/llama.cpp/pull/30555)）。
- リリースアセットで macOS Apple Silicon (KleidiAI enabled)、Ubuntu x64 (ROCm 10.0)、openEuler が DISABLED になっている（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13555)）。

### D. 未確認事項

- 修正後の実機テスト結果および性能数値はPR本文に未記載。
- 独立再現の有無は未確認。

### E. 次の確認

Adreno 850新ドライバ環境で q4_0 MUL_MAT (n &gt; 2) がアボートせず正常動作することを確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13555](https://github.com/ggml-org/llama.cpp/releases/tag/b13555) · 確認 2026-12-21T14:55:05+09:00 — b13555がprerelease=trueで2026-12-20T20:51:28Zに公開され、PR #30555を収録していることを確認。
- [https://github.com/ggml-org/llama.cpp/pull/30555](https://github.com/ggml-org/llama.cpp/pull/30555) · 確認 2026-12-21T14:55:09+09:00 — PR #30555が2026-12-20T19:13:09Zにマージ済みであること、不具合原因と修正方針を確認。

## New · b13556

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] PR #35298「opencl : use 32-bit transpose when restoring Q4_0 bin-kernel weights」を収録した ggml-org/llama.cpp プレリリース（b13556、2026-12-20T21:11:42Z公開）。ggml_cl_mul_mat_dequant_quant_to_f16 内でAdreno Q4_0 bin-kernel重みを復元する際に transpose_2d_as_16b ではなく transpose_2d_as_32b を使用するよう修正し、非連続view・broadcast viewがサイレントに誤結果を出す不具合を解消。test-backend-ops に MUL_MAT の2ケース（k=256, k_v=512 および k=512, nr=\[2,1\], m_v=576）を追加。（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13556), [出典](https://github.com/ggml-org/llama.cpp/pull/35298)）

**判定理由：** \[推論\] サイレントな計算誤りを防ぐ正確性バグ修正であり、連続非view重みの通常モデル実行では性能影響がないと投稿者が明記しているため要検討と判定した。\[事実\] PR #35298は2026-12-20T20:00:28Zにマージされ、b13556に収録されている。

**評価環境：** OpenCL (Adreno) バックエンド、test-backend-ops の MUL_MAT 2ケース（master 80d05b1e6 と比較）。

### B. 性能報告と再現状況

- 投稿者の検証（MultiVerse2501）: 追加した test-backend-ops MUL_MAT の非連続viewケース（k=256, k_v=512）およびbroadcast viewケース（k=512, nr=\[2,1\], m_v=576）が master (80d05b1e6) で失敗し、本変更で通過した（[出典](https://github.com/ggml-org/llama.cpp/pull/35298)）。
- 独立再現: 未確認（独立した第三者ソースは未調査）。

### C. 負の情報

- 修正前は非連続viewおよびbroadcast viewの2D Q4_0 bin-kernel重みが dequant-to-f16 フォールバック経路で16-bit復元ミスマッチによりサイレントに誤結果を出力していた（[出典](https://github.com/ggml-org/llama.cpp/pull/35298)）。
- リリースアセットで macOS Apple Silicon (KleidiAI enabled)、Ubuntu x64 (ROCm 10.0)、openEuler が DISABLED になっている（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13556)）。

### D. 未確認事項

- 取得範囲外の詳細テストログおよび対象Adreno世代の全範囲。
- 独立再現の有無は未確認。

### E. 次の確認

OpenCL (Adreno) で Q4_0 モデルのview操作を含むワークロードを実行する場合は、test-backend-ops の該当ケースが通過することを確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13556](https://github.com/ggml-org/llama.cpp/releases/tag/b13556) · 確認 2026-12-21T14:55:05+09:00 — b13556がprerelease=trueで2026-12-20T21:11:42Zに公開され、PR #35298を収録していることを確認。
- [https://github.com/ggml-org/llama.cpp/pull/35298](https://github.com/ggml-org/llama.cpp/pull/35298) · 確認 2026-12-21T14:55:10+09:00 — PR #35298が2026-12-20T20:00:28Zにマージ済みであること、修正内容と追加テストケースを確認。

## New · b13557

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] PR #30183「opencl: gated delta net chunked prefill and recurrent-cache fusions, mamba2 ssm_scan row fold」を収録した ggml-org/llama.cpp プレリリース（b13557、2026-12-20T21:32:07Z公開）。(1) Gated Delta NetのWY形式チャンク化prefill（X2-90とAdreno 850を除くA8xでデフォルト有効、GGML_OPENCL_GDN_CHUNK=0/1で切替可）およびmamba2 ssm_scanの4行fold（d_state=128かつhead_dim%4==0、GGML_OPENCL_SSM_ROWS=1で旧動作）、(2) 状態スナップショットをrecurrent cacheへ直接書き込む融合（GGML_OPENCL_FUSE_GDN_CACHE=0で無効化可）、(3) 入力状態をrecurrent cacheから直接読み込む融合を実装。（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13557), [出典](https://github.com/ggml-org/llama.cpp/pull/30183)）

**判定理由：** \[推論\] Gated Delta Net / Mamba2 系モデルのOpenCL prefill・decode双方に関わる大きなカーネル融合・最適化であり、デフォルト有効化される対象環境での性能・精度確認の価値が高いため要実測と判定した。\[事実\] PR #30183は2026-12-20T21:03:27Zにマージされ、b13557に収録されている。

**評価環境：** OpenCLバックエンド（チャンク化prefillのデフォルト有効対象は X2-90 および Adreno 850 を除く A8x）。

### B. 性能報告と再現状況

- 投稿者の主張（wanghqc）: 3コミット構成でチャンク化GDN prefill、mamba2 ssm_scan 4行fold、recurrent cacheへの直接読み書き融合を実装（[出典](https://github.com/ggml-org/llama.cpp/pull/30183)）。
- 独立再現: 未確認（独立した第三者ソースは未調査）。

### C. 負の情報

- Adreno 850はデフォルトのチャンク化prefill対象外とされている。またチャンク化prefill経路のopはrecurrent cache融合の対象外（[出典](https://github.com/ggml-org/llama.cpp/pull/30183)）。
- リリースアセットで macOS Apple Silicon (KleidiAI enabled)、Ubuntu x64 (ROCm 10.0)、openEuler が DISABLED になっている（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13557)）。

### D. 未確認事項

- 取得したPR本文の先頭範囲にはベンチマーク数値が含まれておらず、性能改善幅・精度検証結果は未確認。
- 独立再現の有無は未確認。

### E. 次の確認

Gated Delta Net / Mamba2 系モデルをOpenCL (Adreno) で実行し、GGML_OPENCL_GDN_CHUNK・GGML_OPENCL_FUSE_GDN_CACHE・GGML_OPENCL_SSM_ROWS の各オプション有無で速度と出力精度を比較実測する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13557](https://github.com/ggml-org/llama.cpp/releases/tag/b13557) · 確認 2026-12-21T14:55:05+09:00 — b13557がprerelease=trueで2026-12-20T21:32:07Zに公開され、PR #30183を収録していることを確認。
- [https://github.com/ggml-org/llama.cpp/pull/30183](https://github.com/ggml-org/llama.cpp/pull/30183) · 確認 2026-12-21T14:55:10+09:00 — PR #30183が2026-12-20T21:03:27Zにマージ済みであること、3コミットの変更概要と環境変数・デフォルト有効条件を確認。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
