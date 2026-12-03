# 検証レポート

**更新：2026-12-03 15:28:15 JST**

[最新の検証](../../README.md)

## 🆕 NEW · b12937: mtmd : emit the first Drama 3 streaming audio frame immediately (#33512)

**🔵 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] Drama 3のストリーミング音声を最初の1フレームでデコードし、後続は7フレーム単位を維持する変更。PR #33512はマージ済みで、b12937に収録（[出典](https://github.com/ggml-org/llama.cpp/pull/33512) 、[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12937) 、2026-12-03T15:27:12+09:00）。

**判定理由：** \[推論\] 初回音声出力の遅延改善に検討価値があり、波形も変わるという投稿者報告があるため、遅延と音質を併せて実測する必要がある（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33512) 、2026-12-03T15:27:12+09:00）。

**評価環境：** \[事実\] 投稿者測定はRTX 4070 SUPER、Windows、同じDrama 3重み・配置、12.49 s参照音声、固定seed、ウォームアップ後3回の中央値。TTFAは最初の2,048-sample PCMフレームまでの時間（[出典](https://github.com/ggml-org/llama.cpp/pull/33512) 、2026-12-03T15:27:12+09:00）。

### B. 性能報告と再現状況

- \[事実\] 投稿者測定: Prefix cache Disabled (upstream baseline)では6,573 msから6,276 ms、-297 ms (-4.5%)。Hit (with prototype ref cache)では712 msから511 ms、-201 ms (-28.2%)。後者はprototype ref cacheを含む別条件（[出典](https://github.com/ggml-org/llama.cpp/pull/33512) 、2026-12-03T15:27:12+09:00）。
- \[事実\] 投稿者説明ではFish S2の初回バッチ、非ストリーミング、最終flushの挙動を維持する（[出典](https://github.com/ggml-org/llama.cpp/pull/33512) 、2026-12-03T15:27:12+09:00）。
- \[事実\] ランタイムのLICENSEはMIT Licenseで、著作権表示・許諾表示の保持を条件に販売等を許諾し、商用利用可能。モデル重みの許諾には適用できない（[出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/b12937/LICENSE) 、2026-12-03T15:27:12+09:00）。

### C. 負の情報

- \[事実\] 投稿者は初回チャンク境界の変更で波形が少し変わると報告し、当該クリップの従来バッチに対する値を45.3 dB SNRと記載している（[出典](https://github.com/ggml-org/llama.cpp/pull/33512) 、2026-12-03T15:27:12+09:00）。
- \[事実\] b12937はPre-release表記（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12937) 、2026-12-03T15:27:12+09:00）。

### D. 未確認事項

- 独立した性能再現は未確認。取得したPRのレビュー・テスト報告を独立再現には数えない。
- 実測時の正確な重み識別子、量子化、配置詳細、CUDA設定、音質への一般的な影響は未確認。
- 変更はmtmdの音声生成処理であり、バックエンド別の効果は未確認。他ランタイムへの対応は該当なし。
- ランタイム更新のため重み公開URL、パラメータ数、量子化版は該当なし。Drama 3自体の公開条件は今回未検証。
- 基準モデル、利用者の測定環境、速度下限は未決・未確認。
- 撤回項目は該当なし。入力のevent_timeと公開ページの日時表示の対応は未確認。

### E. 次の確認

\[推論\] 同一ハードウェア・重み・量子化・配置・参照音声・seedで変更前後を比較し、キャッシュ無効とヒットを分けてTTFA、継続出力、音質を測定する。Fish S2と非ストリーミングも回帰確認条件とする（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33512) 、2026-12-03T15:27:12+09:00）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b12937](https://github.com/ggml-org/llama.cpp/releases/tag/b12937) · 確認 2026-12-03T15:27:12+09:00 — \[事実\] 再取得済み。変更説明、PR参照、Pre-release表記を照合。
- [https://github.com/ggml-org/llama.cpp/pull/33512](https://github.com/ggml-org/llama.cpp/pull/33512) · 確認 2026-12-03T15:27:12+09:00 — \[事実\] 再取得済み。マージ、処理変更、投稿者測定の条件と値、波形変化を照合。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/b12937/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/b12937/LICENSE) · 確認 2026-12-03T15:27:12+09:00 — \[事実\] 再取得済み。MIT Licenseの販売許諾と表示保持条件を照合。

## 🆕 NEW · b12927

**🟢 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] 量子化CUDA k_get_rowsのループストライドを修正し、冗長な反復と出力への重複書き込みを避ける変更。PR #33140はマージ済みでb12927に収録（[出典](https://github.com/ggml-org/llama.cpp/pull/33140) 、[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12927) 、2026-12-03T15:27:12+09:00）。

**判定理由：** \[推論\] CUDAの量子化処理に関する具体的な不具合修正で、追加検討する価値がある。投稿者のカーネル測定からモデル全体の速度改善は確定できない（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33140) 、2026-12-03T15:27:12+09:00）。

**評価環境：** \[事実\] 投稿者測定はRTX 5090、同じソースの対応するベースラインとの比較、交互に実施したNCU測定5ラウンドの中央値。decode (1 × 1024)とprefill (117 × 1024)のカーネルを評価（[出典](https://github.com/ggml-org/llama.cpp/pull/33140) 、2026-12-03T15:27:12+09:00）。

### B. 性能報告と再現状況

- \[事実\] 投稿者測定: median kernel speedupsはdecodeで1.085×、prefillで1.067×。Global store sectorsは両条件で33.3%減少（[出典](https://github.com/ggml-org/llama.cpp/pull/33140) 、2026-12-03T15:27:12+09:00）。
- \[事実\] 投稿者はcuVeinのPCDepGraphで確認したcross-CTA WAW address overlapが修正後に消失し、test-backend-opsが通過したと報告。これは投稿者の検証であり独立再現ではない（[出典](https://github.com/ggml-org/llama.cpp/pull/33140) 、2026-12-03T15:27:12+09:00）。
- \[事実\] LICENSEはMIT Licenseで、著作権表示・許諾表示の保持を条件に販売等を許諾し、商用利用可能（[出典](https://raw.githubusercontent.com/ggml-org/llama.cpp/b12927/LICENSE) 、2026-12-03T15:27:12+09:00）。

### C. 負の情報

- \[事実\] 修正対象は従来の量子化CUDAカーネルにおける冗長反復と重複出力書き込みで、リリース説明はne00 &gt; 256を条件として記載する。モデル出力の誤りが発生したとの断定はできない（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12927) 、2026-12-03T15:27:12+09:00）。
- \[事実\] b12927はPre-release表記（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b12927) 、2026-12-03T15:27:12+09:00）。

### D. 未確認事項

- 独立した性能再現は未確認。レビュー承認やCI通過を独立再現には数えない。
- 投稿者のOS、CUDA・ドライバ版、量子化形式、完全な実行コマンドは未確認。
- モデル全体のtok/s、メモリ、品質への影響、他GPUでの効果、新たな回帰は未確認。
- 対象バックエンドはCUDA。他バックエンドの改善は未確認で、リリース全差分の影響は未検証。
- ランタイム更新のため重み公開URL、パラメータ数、量子化版、他ランタイムでのモデル対応は該当なし。
- 基準モデル、利用者の測定環境、速度下限は未決・未確認。撤回項目は該当なし。

### E. 次の確認

\[推論\] CUDA量子化推論で当該カーネルを使用する条件を確認し、同一ソースの修正有無だけを変え、GPU・量子化形式・入力形状・ビルド条件を固定して演算結果とカーネル時間を比較する。モデル全体の速度は別に測定する（根拠: [出典](https://github.com/ggml-org/llama.cpp/pull/33140) 、2026-12-03T15:27:12+09:00）。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b12927](https://github.com/ggml-org/llama.cpp/releases/tag/b12927) · 確認 2026-12-03T15:27:12+09:00 — \[事実\] 再取得済み。CUDA修正、PR参照、発生条件、Pre-release表記を照合。
- [https://github.com/ggml-org/llama.cpp/pull/33140](https://github.com/ggml-org/llama.cpp/pull/33140) · 確認 2026-12-03T15:27:12+09:00 — \[事実\] 再取得済み。マージ、量子化CUDAカーネルの修正、投稿者測定の条件と値を照合。
- [https://raw.githubusercontent.com/ggml-org/llama.cpp/b12927/LICENSE](https://raw.githubusercontent.com/ggml-org/llama.cpp/b12927/LICENSE) · 確認 2026-12-03T15:27:12+09:00 — \[事実\] 再取得済み。MIT Licenseの販売許諾と表示保持条件を照合。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
