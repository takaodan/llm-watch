# 検証レポート

**更新：2026-12-06 12:31:43 JST**

[最新の検証](../../README.md)

## 🆕 NEW · b13023

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] b13023はHexagonのGated Delta Net prefillと演算融合の改善を記載（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13023)、2026-12-06取得）。

**判定理由：** \[推論\] アクセラレータ上のprefill改善と不具合修正に価値があり、性能と出力一致の確認が必要（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33831) の投稿者報告）。

**評価環境：** \[事実\] 投稿者の評価対象はHexagon v85およびdual-v73、Qwen3.5のQ4_0、4K prompt（[出典](https://github.com/ggml-org/llama.cpp/pull/33831)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はQwen3.5-4B、v85、4K prefillを4324 t/sから5162 t/s、+19.4%と報告している（[出典](https://github.com/ggml-org/llama.cpp/pull/33831)、2026-12-06取得）。
- \[事実\] 関連PRは取得時にOpen表示だった（[出典](https://github.com/ggml-org/llama.cpp/pull/33831)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseは、著作権・許諾表示保持等を条件に商用利用を許す（根拠: 販売を含む許諾、[出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 投稿者はGDN replay DMA FIFOの不具合と、ubatch境界での融合漏れによる性能低下を修正したと説明している（[出典](https://github.com/ggml-org/llama.cpp/pull/33831)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] リリース記載と関連PRのOpen表示の整合、マージ状態の確定、投稿者測定の完全な再実行条件、独立再現、利用者実測は未確認（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13023) および [出典](https://github.com/ggml-org/llama.cpp/pull/33831)、2026-12-06取得）。
- \[推論\] ランタイム候補のため、重み公開URL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: 同リリースの変更内容）。
- \[事実\] 対象タグ固有のLICENSE、依存物と使用モデルの利用条件、追加の回帰は未確認。

### E. 次の確認

\[推論\] 収録コミットとPR状態を確認し、同じモデル・量子化・Hexagon世代・prompt長で更新前後のprefill、decode、メモリ、出力一致を比較する（根拠: 関連PRの評価条件）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13023](https://github.com/ggml-org/llama.cpp/releases/tag/b13023) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] Hexagon最適化と融合修正のリリース記載を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/33831](https://github.com/ggml-org/llama.cpp/pull/33831) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Open表示、投稿者の性能報告と不具合修正説明を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] masterのMIT License原文と販売許諾・表示保持条件を再確認。

## 🆕 NEW · b13019

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] b13019はggml-etのsoftmaxとssm_scanのinline asm clobber・制約修正を収録（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13019)、2026-12-06取得）。

**判定理由：** \[推論\] コンパイラに伝えるレジスタ変更情報の修正であり、対象バックエンドの正確性維持に検討価値がある（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33689) の変更説明）。

**評価環境：** \[事実\] 投稿者はriscv64-unknown-elf-objdumpによる逆アセンブルと、ET0でGGML_ET_UBERKERNEL=0および1のtest-backend-opsを確認方法として記載（[出典](https://github.com/ggml-org/llama.cpp/pull/33689)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] PR #33689はMergedで、書き換える累積レジスタのclobber宣言とmask保存operandの出力制約を修正（[出典](https://github.com/ggml-org/llama.cpp/pull/33689)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) の販売許諾、2026-12-06取得）。

### C. 負の情報

- \[事実\] 修正前はsoftmaxとssm_scanで書き換えるレジスタのclobber宣言等が不足していたとの説明がある（[出典](https://github.com/ggml-org/llama.cpp/pull/33689)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] tok/s等の性能値、完全なハードウェア仕様、独立した性能再現、利用者実測、追加回帰は未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/33689)、2026-12-06取得）。
- \[推論\] ランタイム修正のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: 同PR）。
- \[事実\] 対象タグ固有のLICENSEと依存物・モデルの利用条件は未確認。

### E. 次の確認

\[推論\] ET環境でコンパイラ条件を固定し、softmaxとssm_scanの正確性および実モデル出力を更新前後で確認する（根拠: PR #33689の修正対象）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13019](https://github.com/ggml-org/llama.cpp/releases/tag/b13019) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] #33689収録を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/33689](https://github.com/ggml-org/llama.cpp/pull/33689) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] Merged表示、asm修正と投稿者の確認方法を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · b13018

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] b13018はQ5_K repacked GEMVのSVE実装を収録し、関連PR #31736はMerged（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13018) および [出典](https://github.com/ggml-org/llama.cpp/pull/31736)、2026-12-06取得）。

**判定理由：** \[推論\] Arm CPU上の量子化推論高速化を具体的な測定で確認する価値がある（根拠: PR #31736のNEON/SVE比較）。

**評価環境：** \[事実\] AWS Graviton3/Graviton3E、SVE VL=256、i8mm、GCC、-DGGML_NATIVE=ONで評価し、モデル測定はGraviton3E hpc7g.16xlarge、Llama-3.1-8B-Instruct Q5_K_S、llama-bench -n 128 -p 0、3 rotated roundsの平均（[出典](https://github.com/ggml-org/llama.cpp/pull/31736)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者のtg t/sは4 threadsでNEON 7.65、SVE 11.99、1.57x、32 threadsで35.63、37.83、1.06x（[出典](https://github.com/ggml-org/llama.cpp/pull/31736)、2026-12-06取得）。
- \[事実\] SVE経路は256-bitとSVE I8MMを条件とし、他のvector長では既存NEON経路へ進むと説明されている（[出典](https://github.com/ggml-org/llama.cpp/pull/31736)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 投稿者はtest-backend-opsがrepack buffer typeを検証しないため、別のharnessで正確性を確認したと記載（[出典](https://github.com/ggml-org/llama.cpp/pull/31736)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] 独立した性能再現、利用者実測、追加回帰、対象タグ固有のLICENSEと依存物・モデルの利用条件は未確認。
- \[推論\] ランタイム候補のためモデル重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/31736)）。

### E. 次の確認

\[推論\] 対応SVE/i8mm CPUで同一Q5_K_S重みとthread数を固定し、repack kernelの正確性、tg速度、メモリ帯域依存を比較する（根拠: PR #31736の評価条件）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13018](https://github.com/ggml-org/llama.cpp/releases/tag/b13018) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] SVE実装の収録を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/31736](https://github.com/ggml-org/llama.cpp/pull/31736) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示、対応条件、投稿者のGraviton3E測定表を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · b13017

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] b13017はAMD RDNA3/4向けVulkan vision encoder最適化を収録し、PR #33800はMerged（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13017) および [出典](https://github.com/ggml-org/llama.cpp/pull/33800)、2026-12-06取得）。

**判定理由：** \[推論\] マルチモーダル入力の前処理時間短縮に検討価値があり、実画像での速度・精度確認が必要（根拠: PR #33800の画像encoder測定）。

**評価環境：** \[事実\] Radeon 8060SとRadeon AI PRO R9700、Vulkan、1120 × 1600 RGB、1,750 image tokens、Qwen4-35B-A3BのQ8_0 projectorによるmtmd_encode_chunkを評価（[出典](https://github.com/ggml-org/llama.cpp/pull/33800)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者のRadeon 8060S測定はMaster 2,002,800 µs、FA Update 1,440,215 µs、FA + Matmul Update 1,105,712 µs、ROCm 1,081,016 µs（[出典](https://github.com/ggml-org/llama.cpp/pull/33800)、2026-12-06取得）。
- \[事実\] 同条件のRadeon AI PRO R9700は506,502 µs、294,352 µs、264,117 µs、314,018 µs（[出典](https://github.com/ggml-org/llama.cpp/pull/33800)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] 独立再現、利用者実測、画質・入力形状ごとの回帰、driver等の完全な再実行条件、対象タグ固有のLICENSEと依存物・モデルの条件は未確認。
- \[推論\] ランタイム候補のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33800)）。

### E. 次の確認

\[推論\] GPU・driver・projector・画像token数を固定し、更新前後のencoder遅延と出力を比較する（根拠: PR #33800の条件付き性能報告）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13017](https://github.com/ggml-org/llama.cpp/releases/tag/b13017) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] Pre-release表示とVulkan最適化の収録を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/33800](https://github.com/ggml-org/llama.cpp/pull/33800) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示、画像条件と投稿者の測定表を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · b13016

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] b13016はf8_e4m3 dot productの局所変数をarch guard内へ移し、非AVX x86のビルド失敗を修正（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13016)、2026-12-06取得）。

**判定理由：** \[推論\] 対象CPU向けビルドを回復する修正として検討価値がある（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33810) のエラー報告）。

**評価環境：** \[事実\] 関連PRはAVX2/AVX512のないx64、sse42、sandybridgeターゲットでのunused-variableエラーを対象とする（[出典](https://github.com/ggml-org/llama.cpp/pull/33810)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] PR #33810はMergedで、#33714で導入されたビルド失敗を修正すると説明（[出典](https://github.com/ggml-org/llama.cpp/pull/33810)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 修正対象は-Werror=unused-variableによるビルド回帰（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13016)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] 推論性能値、独立性能再現、利用者によるビルド・動作確認、追加回帰は未確認。
- \[推論\] ランタイム修正のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33810)）。
- \[事実\] 対象タグ固有のLICENSEと依存物・モデルの条件は未確認。

### E. 次の確認

\[推論\] 対象のx86 presetとコンパイラでビルド成功および推論の起動を確認する（根拠: PR #33810の回帰条件）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13016](https://github.com/ggml-org/llama.cpp/releases/tag/b13016) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] ビルド回帰修正の収録を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/33810](https://github.com/ggml-org/llama.cpp/pull/33810) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] Merged表示と対象x86構成を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · b13015: model : apply control vectors in qwen4exp (#33786)

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] b13015はqwen4expへのcontrol vector適用修正を収録し、PR #33786はMerged（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13015) および [出典](https://github.com/ggml-org/llama.cpp/pull/33786)、2026-12-06取得）。

**判定理由：** \[推論\] 指定した制御が無視される機能不具合の修正として検討価値がある（根拠: PR #33786のbuild_cvec呼び出し欠落の説明）。

**評価環境：** \[事実\] qwen4exp architectureの--control-vectorとllama_set_adapter_cvecが対象で、ハードウェア固有の性能評価条件は未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/33786)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は各layerの最後のhyper-connection combine直後にbuild_cvecを追加し、全hc streamへ同じ方向を加えると説明（[出典](https://github.com/ggml-org/llama.cpp/pull/33786)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 修正前のqwen4expではcontrol vector指定が黙って無視されていたとの報告（[出典](https://github.com/ggml-org/llama.cpp/pull/33786)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] 制御効果の定量評価、性能値、独立再現、利用者実測、追加回帰は未確認。
- \[推論\] ランタイム修正のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33786)）。
- \[事実\] 対象タグ固有のLICENSEと依存物・モデルの条件は未確認。

### E. 次の確認

\[推論\] 同一qwen4exp重み・prompt・seedでcontrol vectorの有無と強度を変え、効果と未指定時の出力を確認する（根拠: PR #33786の修正対象）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13015](https://github.com/ggml-org/llama.cpp/releases/tag/b13015) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] control vector修正の収録を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/33786](https://github.com/ggml-org/llama.cpp/pull/33786) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示と適用位置・既存不具合の説明を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · b13014

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] b13014のコミットfda623aはVega20のMMVQ/MMQ切替調整で、関連PR #33448はMerged（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13014) および [出典](https://github.com/ggml-org/llama.cpp/commit/fda623ac3b302a1b92824e5abaf1974954935e7c) および [出典](https://github.com/ggml-org/llama.cpp/pull/33448)、2026-12-06取得）。

**判定理由：** \[推論\] 量子化モデルの小batch処理・speculative verify高速化が期待でき、対象GPUでの確認価値がある（根拠: PR #33448のpp8測定）。

**評価環境：** \[事実\] AMD Instinct MI50 32GB、gfx906、ROCm、Qwen3.8-27B、llama-bench -ngl 99 -fa 1 -ctk q8_0 -ctv q4_0 -r 3（[出典](https://github.com/ggml-org/llama.cpp/pull/33448)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はpp8でQ4_0が80.99から112.23 t/s、+38.6%、UD-Q4_K_XLが66.75から89.41 t/s、+33.9%と報告（[出典](https://github.com/ggml-org/llama.cpp/pull/33448)、2026-12-06取得）。
- \[事実\] 投稿者の185/185 MUL_MAT tests成功は正確性テストであり、独立した性能再現ではない（[出典](https://github.com/ggml-org/llama.cpp/pull/33448)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 投稿者は既存の切替条件でpp8がpp16より遅くなる状況を報告している（[出典](https://github.com/ggml-org/llama.cpp/pull/33448)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] 独立性能再現、利用者実測、speculative decoding全体への効果、追加回帰は未確認。
- \[推論\] ランタイム候補のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33448)）。
- \[事実\] 対象タグ固有のLICENSEと依存物・モデルの条件は未確認。

### E. 次の確認

\[推論\] MI50でモデル・量子化・KV形式を固定し、小batchのprefillとspeculative verify全体の遅延・出力を比較する（根拠: PR #33448の対象条件）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13014](https://github.com/ggml-org/llama.cpp/releases/tag/b13014) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] タグとfda623aの対応を再確認。
- [https://github.com/ggml-org/llama.cpp/commit/fda623ac3b302a1b92824e5abaf1974954935e7c](https://github.com/ggml-org/llama.cpp/commit/fda623ac3b302a1b92824e5abaf1974954935e7c) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] 収録変更と#33448の対応を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/33448](https://github.com/ggml-org/llama.cpp/pull/33448) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示と投稿者の性能値・評価条件を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · b13013: mtmd: enforce no_realloc (#33377)

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] b13013はmtmdでno_reallocを強制する変更を収録し、PR #33377はMerged（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13013) および [出典](https://github.com/ggml-org/llama.cpp/pull/33377)、2026-12-06取得）。

**判定理由：** \[推論\] 画像・音声・TTSのメモリ管理改善と入力上限変更の影響を実動作で確認する必要がある（根拠: PR #33377の設計説明と副作用）。

**評価環境：** \[事実\] mtmdの可変画像サイズ、音声、TTS pipelineの埋め込み形状を扱う変更で、性能測定用ハードウェアとbackend別の数値は未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/33377)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は多様な入力形状のメモリ使用量を追跡しやすくするリファクタリングと説明（[出典](https://github.com/ggml-org/llama.cpp/pull/33377)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 既定の最大画像サイズが低くなり、上限を引き上げるにはCLI引数の明示が必要と警告されている（[出典](https://github.com/ggml-org/llama.cpp/pull/33377)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] メモリ削減量・速度、独立再現、利用者実測、用途ごとの入力上限と追加回帰は未確認。
- \[推論\] ランタイム候補のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33377)）。
- \[事実\] 対象タグ固有のLICENSEと依存物・モデルの条件は未確認。

### E. 次の確認

\[推論\] 同一backendで画像サイズ・音声長・TTS入力を固定し、上限到達時の動作、出力、peak memory、遅延を比較する（根拠: PR #33377の対象と副作用）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13013](https://github.com/ggml-org/llama.cpp/releases/tag/b13013) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] mtmd変更の収録を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/33377](https://github.com/ggml-org/llama.cpp/pull/33377) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示、用途と既定画像上限低下の警告を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · b13012

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] b13012の4066b9dはGemma 4 assistantのattention headと共有target KVの配置修正で、PR #33659はMerged（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13012) および [出典](https://github.com/ggml-org/llama.cpp/commit/4066b9d406ec1dd4f82809cd735f515adca607ce) および [出典](https://github.com/ggml-org/llama.cpp/pull/33659)、2026-12-06取得）。

**判定理由：** \[推論\] 複数deviceでのMTP draft実行を妨げる不具合修正であり、対象構成で動作確認が必要（根拠: PR #33659の初回draft decode中断報告）。

**評価環境：** \[事実\] Gemma 4 targetとGemma 4 assistant、-sm tensorによる複数device配置が対象で、具体的なGPU型番は未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/33659)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はtargetのKV所有layerとassistant attention tensorのrotationを整合させる修正と説明（[出典](https://github.com/ggml-org/llama.cpp/pull/33659)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 修正前は初回draft decodeでGGML_ASSERT(all_axes_none_or_mirrored) failedとなる状況が報告されている（[出典](https://github.com/ggml-org/llama.cpp/pull/33659)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] 速度・メモリ値、独立再現、利用者実測、backend別動作と追加回帰は未確認。
- \[推論\] ランタイム候補のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33659)）。
- \[事実\] 対象タグ固有のLICENSEと依存物・モデルの条件は未確認。

### E. 次の確認

\[推論\] device数とsplit設定を固定し、Gemma 4 MTPの初回decode、継続生成、出力一致、速度を更新前後で確認する（根拠: PR #33659の不具合条件）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13012](https://github.com/ggml-org/llama.cpp/releases/tag/b13012) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] タグと4066b9dの対応を再確認。
- [https://github.com/ggml-org/llama.cpp/commit/4066b9d406ec1dd4f82809cd735f515adca607ce](https://github.com/ggml-org/llama.cpp/commit/4066b9d406ec1dd4f82809cd735f515adca607ce) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Gemma 4配置修正と#33659の対応を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/33659](https://github.com/ggml-org/llama.cpp/pull/33659) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示とassert発生条件・修正説明を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · b13011: rpc : add rdma_cm setup path for IB and iWARP (#28494)

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] b13011はRPCにInfiniBand/iWARP用rdma_cm接続経路を追加し、PR #28494はMerged（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13011) および [出典](https://github.com/ggml-org/llama.cpp/pull/28494)、2026-12-06取得）。

**判定理由：** \[推論\] 分散推論の接続と通信遅延に関わる修正として、実ネットワークでの確認が必要（根拠: PR #28494のTCP fallbackとRNR待ちの説明）。

**評価環境：** \[事実\] llama.cpp RPC、native InfiniBand・iWARP、GID probe失敗時のrdma_cm経路が対象で、モデル・NIC・GPU型番等の統一評価条件は未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/28494)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はGID probe失敗時にrdma_cmへfallbackし、接続後のInfiniBand min_rnr_timerを調整すると説明（[出典](https://github.com/ggml-org/llama.cpp/pull/28494)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 従来はnative InfiniBand/iWARPで黙ってTCPを使うこと、iWARPの手動QP遷移の問題、InfiniBandのRNR待ちによる停滞が説明されている（[出典](https://github.com/ggml-org/llama.cpp/pull/28494)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] 条件を揃えたベンダー/投稿者ベンチマーク、独立性能再現、利用者実測、追加回帰は未確認。
- \[推論\] ランタイム候補のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/28494)）。
- \[事実\] 対象タグ固有のLICENSEと依存物・モデルの条件は未確認。

### E. 次の確認

\[推論\] NIC・driver・接続方式・device配置を記録し、実際のRDMA選択、接続安定性、通信と推論遅延を確認する（根拠: PR #28494の修正対象）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13011](https://github.com/ggml-org/llama.cpp/releases/tag/b13011) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] rdma_cm追加の収録を再確認。
- [https://github.com/ggml-org/llama.cpp/pull/28494](https://github.com/ggml-org/llama.cpp/pull/28494) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示、接続経路と既存問題の説明を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · ggml : split MXFP4/NVFP4 offline quantization from the runtime path

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] PR #33844はMXFP4/NVFP4のoffline量子化関数とruntime量子化経路を分離する提案で、Open表示（[出典](https://github.com/ggml-org/llama.cpp/pull/33844)、2026-12-06取得）。

**判定理由：** \[推論\] 量子化処理の変更がruntimeへ波及する範囲を抑える設計として検討価値がある（根拠: 同PRの_impl/_ref分離説明）。

**評価環境：** \[事実\] ggml/src/ggml-quants.cのscalar処理が対象で、投稿者はznver3、-O2と-O0の差分確認を記載（[出典](https://github.com/ggml-org/llama.cpp/pull/33844)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は68-case raw-byte differential、17 input modes、widths 64-4096でoffline出力がmasterとbyte-identicalだったと報告（[出典](https://github.com/ggml-org/llama.cpp/pull/33844)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] Openのためマージ済みとは確認できず、収録リリースは未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/33844)、2026-12-06取得）。
- \[事実\] 独立再現、性能ベンチマーク、利用者実測、追加回帰、PR先端固有のLICENSEと依存物・モデルの条件は未確認。
- \[推論\] ランタイム変更のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: 同PR）。

### E. 次の確認

\[推論\] マージと収録版を追跡し、実モデルのoffline量子化結果とruntime出力が維持されることを確認する（根拠: PR #33844の分離目的）。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/33844](https://github.com/ggml-org/llama.cpp/pull/33844) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Open表示、経路分離と投稿者の差分確認を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · vulkan: add native fp8 matmul support

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] PR #33830はVulkanのFP8 activation量子化とnative FP8 matmul追加で、Open表示（[出典](https://github.com/ggml-org/llama.cpp/pull/33830)、2026-12-06取得）。

**判定理由：** \[推論\] GPU演算速度と既存shader不具合の両面に価値があり、対応GPUで性能・精度確認が必要（根拠: 同PRの演算測定と修正説明）。

**評価環境：** \[事実\] native経路はAMD RDNA4、NVIDIA Ada+のcoopmat1/coopmat2を対象とし、非native比較にはGGML_VK_DISABLE_FP8_MATMUL=1を使用、演算時間は中央値（[出典](https://github.com/ggml-org/llama.cpp/pull/33830)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者のDense M3136 K7680 N8測定は、NVIDIA GB10のMaster/Non-native FP8/Native FP8 enabledが76.91/60.20/36.78 µs/op、Radeon AI PRO R9700が292.66/67.57/26.30 µs/op（[出典](https://github.com/ggml-org/llama.cpp/pull/33830)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 投稿者はFP8 dequant簡略化によりANV shader compiler crashを修正すると説明（[出典](https://github.com/ggml-org/llama.cpp/pull/33830)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] マージおよび収録リリース、独立性能再現、利用者実測、精度の包括評価と追加回帰は未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/33830)、2026-12-06取得）。
- \[推論\] ランタイム候補のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: 同PR）。
- \[事実\] PR先端固有のLICENSEと依存物・モデルの利用条件は未確認。

### E. 次の確認

\[推論\] GPU・driver・FP8形式・activation scaleを固定し、native有無で演算誤差、prefill/decode、VRAM、shader安定性を比較する（根拠: PR #33830の追加経路）。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/33830](https://github.com/ggml-org/llama.cpp/pull/33830) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Open表示、対応GPU、演算測定表とANV修正説明を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · server: return 400 for unsupported media input

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] PR #33825は非対応media入力に400を返す修正案で、Open表示（[出典](https://github.com/ggml-org/llama.cpp/pull/33825)、2026-12-06取得）。

**判定理由：** \[推論\] マルチモーダルAPIで入力エラーを適切に扱う機能修正として検討価値がある（根拠: 同PRのinvalid_argumentへの変更）。

**評価環境：** \[事実\] llama-serverの/v1/chat/completionsへ非対応image_urlを送る再現例があり、HTTP/1.1 400 Bad Requestを記載、ハードウェア・推論backendは未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/33825)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はruntime_errorをinvalid_argumentへ変更し、非対応mediaのテストと期待HTTP応答を更新すると説明（[出典](https://github.com/ggml-org/llama.cpp/pull/33825)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 非対応マルチモーダル入力のエラー処理に関する既存不具合を修正対象としている（[出典](https://github.com/ggml-org/llama.cpp/pull/33825)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] マージ、収録リリース、性能値、独立性能再現、利用者によるAPI確認、追加回帰は未確認。
- \[推論\] ランタイム修正のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33825)）。
- \[事実\] PR先端固有のLICENSEと依存物・モデルの条件は未確認。

### E. 次の確認

\[推論\] マージを追跡し、対応・非対応の画像および音声入力についてHTTP statusとerror bodyを確認する（根拠: PR #33825のmediaエラー処理変更）。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/33825](https://github.com/ggml-org/llama.cpp/pull/33825) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Open表示、例外型変更と投稿者のHTTP再現例を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · test-mtmd-model: Fix MSVC build

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] PR #33811はtest-mtmd-modelのMSVCビルド修正案で、Open表示（[出典](https://github.com/ggml-org/llama.cpp/pull/33811)、2026-12-06取得）。

**判定理由：** \[推論\] マルチモーダルテストのビルド回復として検討価値がある（根拠: 同PRのC3493エラー報告）。

**評価環境：** \[事実\] MSVC、tests/test-mtmd-model.cppのlambda captureに関するコンパイルが対象で、コンパイラの完全な版とハードウェアは未確認（[出典](https://github.com/ggml-org/llama.cpp/pull/33811)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はn_vocab、n_cb、n_codesを暗黙captureできないC3493エラーの修正を報告（[出典](https://github.com/ggml-org/llama.cpp/pull/33811)、2026-12-06取得）。
- \[推論\] 本体masterのMIT Licenseに基づき表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 修正対象はMSVCでtest-mtmd-modelをコンパイルできない問題（[出典](https://github.com/ggml-org/llama.cpp/pull/33811)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] マージ、収録リリース、推論性能値、独立性能再現、利用者のビルド確認、追加回帰は未確認。
- \[推論\] ランタイムのテスト修正のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33811)）。
- \[事実\] PR先端固有のLICENSEと依存物・モデルの条件は未確認。

### E. 次の確認

\[推論\] マージと収録版を追跡し、同じMSVC構成でtest-mtmd-modelのビルドと実行を確認する（根拠: PR #33811の対象）。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/33811](https://github.com/ggml-org/llama.cpp/pull/33811) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Open表示とMSVCエラー報告を再確認。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/master/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] MIT License原文を再確認。

## 🆕 NEW · v0.35.0rc1

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] v0.35.0rc1の76491c6はflashinfer-pythonを0.7.6.post1へ更新するコミットで、PR #71868はMerged（[出典](https://github.com/vllm-project/vllm/releases/tag/v0.35.0rc1) および [出典](https://github.com/vllm-project/vllm/commit/76491c69304a0da39d7a99d591000285745a0206) および [出典](https://github.com/vllm-project/vllm/pull/71868)、2026-12-06取得）。

**判定理由：** \[推論\] H100のMoE kernel起動時のコンパイル回帰対策として検討価値があり、cold startの確認が必要（根拠: PR #71868の動機）。

**評価環境：** \[事実\] CUDA、H100 SXM/SM90、nvccとninjaが存在する環境、installed generic SM90 AOT moduleの選択が対象（[出典](https://github.com/vllm-project/vllm/pull/71868)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はFlashInfer 0.7.6がgeneric AOTを迂回してJITする状況と、0.7.6.post1への更新による対策を説明（[出典](https://github.com/vllm-project/vllm/pull/71868)、2026-12-06取得）。
- \[推論\] 本体mainのApache License 2.0は原文の著作権・特許許諾と再配布等の条件に従う商用利用を許す（根拠: [出典](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 投稿者は従来のcold JITが~13.5+ min per podを要し、H100 CIのtimeoutとqueue混雑を招いたと報告している（[出典](https://github.com/vllm-project/vllm/pull/71868)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] リリース全変更の網羅、修正後のcold start実測、独立性能再現、利用者実測、追加回帰は未確認。
- \[推論\] ランタイム候補のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/vllm-project/vllm/pull/71868)）。
- \[事実\] 対象タグ固有のLICENSEとFlashInfer等の依存物・使用モデルの個別条件は未確認。

### E. 次の確認

\[推論\] H100でAOT cache、CUDA、compiler条件を固定し、cold start時間、選択module、MoE動作を旧版と比較する（根拠: PR #71868の回帰条件）。

### 出典

- [https://github.com/vllm-project/vllm/releases/tag/v0.35.0rc1](https://github.com/vllm-project/vllm/releases/tag/v0.35.0rc1) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] タグと76491c6の対応を再確認。
- [https://github.com/vllm-project/vllm/commit/76491c69304a0da39d7a99d591000285745a0206](https://github.com/vllm-project/vllm/commit/76491c69304a0da39d7a99d591000285745a0206) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] FlashInfer更新と#71868の対応を再確認。
- [https://github.com/vllm-project/vllm/pull/71868](https://github.com/vllm-project/vllm/pull/71868) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示、H100 cold JIT回帰と依存更新理由を再確認。
- [https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] mainのApache License 2.0原文と許諾条項を再確認。

## 🆕 NEW · \[Model Runner V2\]\[Perf\] Fuse temperature, top-k/top-p, and Gumbel sampling in Triton

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] PR #72121はModel Runner V2のtemperature、top-k/top-p、Gumbel samplingをTritonで融合する提案で、Open表示（[出典](https://github.com/vllm-project/vllm/pull/72121)、2026-12-06取得）。

**判定理由：** \[推論\] sampling速度と一時VRAM削減に具体的な報告があり、対応経路での再測定に価値がある（根拠: 同PRの投稿者測定）。

**評価環境：** \[事実\] NVIDIA L4、Qwen/Qwen2.5-0.5B-Instruct、bs=256、temperature=0.8、top_p=0.95、top_k=50、256 output tokens、各設定6 interleaved runs（[出典](https://github.com/vllm-project/vllm/pull/72121)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はmain 2dffb15734の中央値17,610.7 tok/s、PR 13d9d356b7の23,508.7 tok/s、+33.49% end-to-end throughputと報告（[出典](https://github.com/vllm-project/vllm/pull/72121)、2026-12-06取得）。
- \[事実\] 投稿者はSampler.sample()がUp to 7.58x faster、一時VRAMが-148.8 to -256.8 MiB、seed付き比較で2,048/2,048 tokens identicalと報告（[出典](https://github.com/vllm-project/vllm/pull/72121)、2026-12-06取得）。
- \[推論\] 本体mainのApache License 2.0の許諾・再配布等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE)、2026-12-06取得）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] マージと収録リリース、独立性能再現、利用者実測、ROCm等への性能一般化、追加回帰は未確認。
- \[推論\] ランタイム候補のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/vllm-project/vllm/pull/72121)）。
- \[事実\] PR先端固有のLICENSEと依存物・使用モデルの条件は未確認。

### E. 次の確認

\[推論\] 同じコミット・GPU・sampling条件で出力一致、end-to-end throughput、一時VRAMを確認し、processed logprobs等を使う経路も別に検証する（根拠: PR #72121の融合条件）。

### 出典

- [https://github.com/vllm-project/vllm/pull/72121](https://github.com/vllm-project/vllm/pull/72121) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Open表示、融合条件と投稿者の性能・token一致報告を再確認。
- [https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Apache License 2.0原文を再確認。

## 🆕 NEW · \[Model Runner V2\]\[Perf\] Fuse FP32 logits cast into temperature kernel

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] PR #72119はModel Runner V2でFP32 logits castをtemperature kernelへ融合する提案で、Open表示（[出典](https://github.com/vllm-project/vllm/pull/72119)、2026-12-06取得）。

**判定理由：** \[推論\] filtered samplingのメモリ往復削減に測定根拠があり、対象workloadでの効果確認に価値がある（根拠: 同PRの投稿者測定）。

**評価環境：** \[事実\] NVIDIA L4、Qwen/Qwen2.5-0.5B-Instruct、VLLM_USE_V2_MODEL_RUNNER=1、bs=256、temperature=0.8、top_p=0.95、top_k=50、256 output tokens、各設定6 interleaved runs（[出典](https://github.com/vllm-project/vllm/pull/72119)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はmain 2dffb15734の中央値17,533.8 tok/s、PR d7281ca0b8の19,239.5 tok/s、+9.73% end-to-end throughputと報告（[出典](https://github.com/vllm-project/vllm/pull/72119)、2026-12-06取得）。
- \[事実\] 投稿者は32 prompts、seed=0..31、各64 tokensでbit-identical logitsと同一sampled tokensを報告（[出典](https://github.com/vllm-project/vllm/pull/72119)、2026-12-06取得）。
- \[推論\] 本体mainのApache License 2.0の許諾・再配布等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE)、2026-12-06取得）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] マージと収録リリース、独立性能再現、利用者実測、他モデル・GPUの効果と追加回帰は未確認。
- \[推論\] ランタイム候補のため重みURL・パラメータ総数/活性数・モデル量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/vllm-project/vllm/pull/72119)）。
- \[事実\] PR先端固有のLICENSEと依存物・使用モデルの条件は未確認。

### E. 次の確認

\[推論\] 固定したGPU・コミット・sampling設定で同一出力とthroughputを測り、logits processorやthinking budgetを使う条件も確認する（根拠: PR #72119の融合適用条件）。

### 出典

- [https://github.com/vllm-project/vllm/pull/72119](https://github.com/vllm-project/vllm/pull/72119) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Open表示、融合提案と投稿者のL4測定表を再確認。
- [https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Apache License 2.0原文を再確認。

## 🆕 NEW · Support Transformers fused Mixtral and PhiMoE weights

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] PR #72114はTransformersのfused Mixtral/PhiMoE weightsをvLLMのMoE名へ対応付ける提案で、Open表示（[出典](https://github.com/vllm-project/vllm/pull/72114)、2026-12-06取得）。

**判定理由：** \[推論\] trainer側からのweight転送互換性を回復する修正として検討価値がある（根拠: 同PRのModuleSource読み込み失敗説明）。

**評価環境：** \[事実\] Transformers 5のin-memory parameter stream、Mixtral/PhiMoE、streaming loader、tensor parallel shardingが対象で、TP2 rank-specific slicesのテストを記載、GPU型番は未確認（[出典](https://github.com/vllm-project/vllm/pull/72114)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は既存streaming loader、gate/up splitting、shardingを維持し、full-layer bufferingやreverse conversionを不要と説明（[出典](https://github.com/vllm-project/vllm/pull/72114)、2026-12-06取得）。
- \[推論\] 本体mainのApache License 2.0の許諾・再配布等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] 投稿者はmainでTransformers parameter streamを読むとlayers.0.mlpが存在しないValueErrorになると報告（[出典](https://github.com/vllm-project/vllm/pull/72114)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] マージと収録リリース、実モデルでの独立動作確認、性能値、独立性能再現、利用者実測、追加回帰は未確認。
- \[推論\] weight loaderのランタイム修正のため、モデル重み公開URL・パラメータ総数/活性数・量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/vllm-project/vllm/pull/72114)）。
- \[事実\] PR先端固有のLICENSEと依存物・使用モデルの条件は未確認。

### E. 次の確認

\[推論\] TransformersとvLLMの版を固定し、実際のMixtral/PhiMoE parameter streamの読み込み、TP分割、転送後出力を確認する（根拠: PR #72114の名前対応修正）。

### 出典

- [https://github.com/vllm-project/vllm/pull/72114](https://github.com/vllm-project/vllm/pull/72114) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Open表示、fused weights対応と既存読み込みエラーを再確認。
- [https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Apache License 2.0原文を再確認。

## 🆕 NEW · \[Perf\]\[Qwen4Exp\] FP8 weight-only kernels for FP8-quantized HyperConnection projections

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] PR #72110はQwen4ExpのFP8 HyperConnection weights向けkernelを追加する提案で、Open表示（[出典](https://github.com/vllm-project/vllm/pull/72110)、2026-12-06取得）。

**判定理由：** \[推論\] decode速度とweight memoryの改善報告があり、品質を含む再測定に価値がある（根拠: 同PRの投稿者比較）。

**評価環境：** \[事実\] DGX Spark GB10/SM121、Qwen4-35B-A3B、MXFP4 experts、FP8 attention、FP8 KV cache、MTP 1 draft token、CUDA graphs、greedy、512 output tokensでHC BF16/FP8を比較し、各serverを2回起動（[出典](https://github.com/vllm-project/vllm/pull/72110)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は1 stream essayで78.6 tok/sから82.2 tok/s、+4.5%、8 streamsで313.6 tok/sから337.7 tok/s、+7.7%、weightsが20.92から20.59 GiBと報告（[出典](https://github.com/vllm-project/vllm/pull/72110)、2026-12-06取得）。
- \[事実\] 投稿者のWikiText-2 perplexityはBF16 7.7538、FP8 7.7525、GSM8Kは1,319 questions中1,263と1,265で、差は統計的に有意でないと説明（[出典](https://github.com/vllm-project/vllm/pull/72110)、2026-12-06取得）。
- \[推論\] 本体mainのApache License 2.0の許諾・再配布等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE)、2026-12-06取得）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] マージと収録リリース、独立性能・品質再現、利用者実測、他GPUの効果と追加回帰は未確認。
- \[推論\] kernel追加のランタイム候補として扱うため、モデル重み公開URL・パラメータ総数/活性数・公開量子化版・他ランタイム対応の検証は該当なし（根拠: [出典](https://github.com/vllm-project/vllm/pull/72110) の変更範囲）。
- \[事実\] PR先端固有のLICENSE、測定checkpointの配布条件、依存物・モデルの個別商用利用条件は未確認。

### E. 次の確認

\[推論\] 同じcheckpointとHC精度だけを変え、stream数別のdecode、VRAM、perplexity、task品質を比較する（根拠: PR #72110の条件付き性能・品質報告）。

### 出典

- [https://github.com/vllm-project/vllm/pull/72110](https://github.com/vllm-project/vllm/pull/72110) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Open表示、DGX Spark評価条件と投稿者の速度・メモリ・品質値を再確認。
- [https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE](https://raw.githubusercontent.com/vllm-project/vllm/main/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] Apache License 2.0原文を再確認。

## 🆕 NEW · v0.40.22

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] v0.40.22-rc0はPre-releaseで、Inkling 2 MiniのMetal最適化、MLX会話cache永続化、Qwen4 reasoning level表示修正、EmbeddingGemma 2画像token budget修正を収録（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.22-rc0)、2026-12-06取得）。

**判定理由：** \[推論\] GPU推論速度、会話再開、画像embedding品質に関わるため、用途別の実動作・性能確認に価値がある（根拠: 収録PR #20127、#19745、#20157）。

**評価環境：** \[事実\] Inkling最適化はMetal、画像embedding評価はembeddinggemma-2:740m-q8_0とCUDAで、具体的GPU型番は未確認（[出典](https://github.com/ollama/ollama/pull/20127) および [出典](https://github.com/ollama/ollama/pull/20157)、2026-12-06取得）。

### B. 性能報告と再現状況

- \[事実\] #20127、#19745、#20178、#20157はいずれもMergedで、リリースの変更一覧にも記載されている（[出典](https://github.com/ollama/ollama/pull/20127)、[出典](https://github.com/ollama/ollama/pull/19745)、[出典](https://github.com/ollama/ollama/pull/20178)、[出典](https://github.com/ollama/ollama/pull/20157)、[出典](https://github.com/ollama/ollama/releases/tag/v0.40.22-rc0)、2026-12-06取得）。
- \[事実\] 投稿者はMLXの完了済み会話checkpointを非同期保存し、メモリ回収・モデル切替・runner再起動後に互換stateを復元し、無効stateではprompt processingへ戻ると説明（[出典](https://github.com/ollama/ollama/pull/19745)、2026-12-06取得）。
- \[事実\] CUDA画像embeddingの投稿者測定は1600x1200画像のtransformersとのcosine similarityが0.960から0.9998、480x360画像が0.984から0.998（[出典](https://github.com/ollama/ollama/pull/20157)、2026-12-06取得）。
- \[事実\] Qwen4の表示reasoning levelをoff、low、high、xhighとし、mediumとmax aliasを除く変更（[出典](https://github.com/ollama/ollama/pull/20178)、2026-12-06取得）。
- \[推論\] 本体mainのMIT Licenseに基づき著作権・許諾表示保持等の条件で商用利用可（根拠: [出典](https://raw.githubusercontent.com/ollama/ollama/main/LICENSE)、2026-12-06取得）。

### C. 負の情報

- \[事実\] Inklingの投稿者測定では2K prompt processingのPR + DFlash2 modelが3,028（−1.1%）、mainが3,061であり、全条件が改善しているわけではない（[出典](https://github.com/ollama/ollama/pull/20127)、2026-12-06取得）。
- \[事実\] EmbeddingGemma 2の小画像はmtmdのgrid丸めにより、修正後もreferenceの280 tokensを少し上回ると説明されている（[出典](https://github.com/ollama/ollama/pull/20157)、2026-12-06取得）。

### D. 未確認事項

- \[事実\] Inkling性能表の完全なハードウェア仕様・測定単位、cache復元の実遅延とdisk使用量、独立性能・品質再現、利用者実測、追加回帰は未確認。
- \[推論\] ランタイムリリースのためモデル重みURL・パラメータ総数/活性数・公開量子化版・他ランタイム対応は該当なし（根拠: [出典](https://github.com/ollama/ollama/releases/tag/v0.40.22-rc0) の変更対象）。
- \[事実\] 対象タグ固有のLICENSEと依存物・使用モデルの個別利用条件は未確認。

### E. 次の確認

\[推論\] MetalのInkling生成、MLX会話cache復元、CUDA画像embeddingを別々の固定環境で評価し、旧版との遅延・メモリ・出力品質を比較する（根拠: 各収録PRの異なるbackendと用途）。

### 出典

- [https://github.com/ollama/ollama/releases/tag/v0.40.22-rc0](https://github.com/ollama/ollama/releases/tag/v0.40.22-rc0) · 確認 2026-12-06T03:24:26+00:00 — \[事実\] Pre-release表示と収録変更一覧を再確認。
- [https://github.com/ollama/ollama/pull/20127](https://github.com/ollama/ollama/pull/20127) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示、Metal最適化、DFlash2追加と投稿者の性能表を再確認。
- [https://github.com/ollama/ollama/pull/19745](https://github.com/ollama/ollama/pull/19745) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示、MLX cache保存・復元条件を再確認。
- [https://github.com/ollama/ollama/pull/20178](https://github.com/ollama/ollama/pull/20178) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示とQwen4のreasoning level表示変更を再確認。
- [https://github.com/ollama/ollama/pull/20157](https://github.com/ollama/ollama/pull/20157) · 確認 2026-12-06T03:24:49+00:00 — \[事実\] Merged表示、画像budget修正、cosine similarityと丸め制約を再確認。
- [https://raw.githubusercontent.com/ollama/ollama/main/LICENSE](https://raw.githubusercontent.com/ollama/ollama/main/LICENSE) · 確認 2026-12-06T03:25:13+00:00 — \[事実\] mainのMIT License原文と販売許諾・表示保持条件を再確認。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
