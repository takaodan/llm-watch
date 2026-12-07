# 検証レポート

**更新：2026-12-06 12:39:08 JST**

[最新の検証](../../README.md)

## 🆕 NEW · v0.40.21

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] Qwen4-35B-A3Bの利用案内、llama.cpp b12973への更新、CUDA WoAプリセットへのsm120追加を収録（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、取得日2026-12-06）。

**判定理由：** \[推論\] 新モデル対応とGPUバックエンドの拡張に検討価値があるが、速度向上を示す測定結果とは区別する（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、取得日2026-12-06）。

**評価環境：** \[事実\] sm120追加の対象はRTX Pro 6000 Blackwell、llama_cuda_v13_windows_arm64プリセットで、投稿者はローカル動作確認を記載（[出典](https://github.com/ollama/ollama/pull/20138) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] llama.cpp更新PR #20145はMergedで、リリースと同じコミットe0e7301を確認（[出典](https://github.com/ollama/ollama/pull/20145) 、[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、取得日2026-12-06）。
- \[事実\] CUDAプリセット変更PR #20138はMergedであり、投稿者の動作確認は独立した性能再現ではない（[出典](https://github.com/ollama/ollama/pull/20138) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] 確認したリリース本文には具体的な回帰測定の記載がなく、回帰の有無は未確認（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] ベンダーの性能値、独立性能再現、利用者実測は未確認で、重み・モデルパラメータ・モデル量子化はランタイム候補のため該当なし（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、取得日2026-12-06）。
- \[事実\] この版のLICENSE原文と商用利用条件は未確認（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] 同じQwen4重み、量子化、入力長、生成長、並列数で旧版との品質・TTFT・生成速度・メモリを比較し、Windows ARM64 CUDAは別条件で動作確認する（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/releases/tag/v0.40.21](https://github.com/ollama/ollama/releases/tag/v0.40.21) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してQwen4案内、b12973更新、sm120追加の記載を照合。
- [https://github.com/ollama/ollama/pull/20145](https://github.com/ollama/ollama/pull/20145) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] Mergedとマージコミットe0e7301を照合。
- [https://github.com/ollama/ollama/pull/20138](https://github.com/ollama/ollama/pull/20138) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] Merged、Windows ARM64 CUDAプリセット、投稿者によるローカル動作確認を照合。

## 🆕 NEW · v0.40.21-rc0

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\] タグのコミットはe0e7301で、本文はllama.cpp: version bump b12973 (#20145)（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21-rc0) 、取得日2026-12-06）。

**判定理由：** \[推論\] 正式版v0.40.21も同じコミットを指すため、別の採用候補としての優先度は低い（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21-rc0) 、[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、取得日2026-12-06）。

**評価環境：** \[事実\] llama.cpp更新であり、このタグ本文のハードウェア別評価条件は未確認（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21-rc0) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 対応するPR #20145はMerged（[出典](https://github.com/ollama/ollama/pull/20145) 、取得日2026-12-06）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] 性能値、独立性能再現、利用者実測、LICENSE原文に基づく商用利用条件は未確認で、モデル固有項目は該当なし（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21-rc0) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] 実測は同じコミットの正式版を用い、RC固有の配布物差分が必要な場合だけ追加確認する（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21-rc0) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/releases/tag/v0.40.21-rc0](https://github.com/ollama/ollama/releases/tag/v0.40.21-rc0) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してタグ、コミット、b12973更新の本文を照合。
- [https://github.com/ollama/ollama/releases/tag/v0.40.21](https://github.com/ollama/ollama/releases/tag/v0.40.21) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 正式版もe0e7301を指すことを照合。
- [https://github.com/ollama/ollama/pull/20145](https://github.com/ollama/ollama/pull/20145) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 更新PRのMerged状態を照合。

## 🆕 NEW · v0.40.20

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] MedGemma 2の利用案内とMolmo 3対応を掲載し、Molmo 3のpointing・segmentationを含む空間理解機能を案内（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

**判定理由：** \[推論\] 医療マルチモーダル用途と画像のgrounding用途に価値があり、入出力の整合性と動作条件を実測する必要がある（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

**評価環境：** \[事実\] Molmo 3はこのリリースではApple silicon対応と明記され、対応PRはMLXモデル追加とサーバーgrounding追加（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、[出典](https://github.com/ollama/ollama/pull/20126) 、[出典](https://github.com/ollama/ollama/pull/20131) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] PR #20126と#20131はいずれもMergedで、正式版本文が両PRを収録変更として参照（[出典](https://github.com/ollama/ollama/pull/20126) 、[出典](https://github.com/ollama/ollama/pull/20131) 、[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] Molmo 3の他プラットフォーム対応は今後と記載され、この版での全バックエンド対応は主張できない（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] 性能値、独立性能再現、利用者実測、LICENSE原文に基づく商用利用条件は未確認で、モデル固有項目は該当なし（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。
- \[事実\] 入力のイベント日時とページの表示日時に差があるため、公開日時の確定は保留し、本文の取得事実だけを採用（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] Apple siliconの機種・メモリ、重み、画像解像度、量子化を固定し、pointing・segmentationの出力と遅延・メモリを検証する（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/releases/tag/v0.40.20](https://github.com/ollama/ollama/releases/tag/v0.40.20) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してMedGemma 2、Molmo 3、Apple silicon限定の記載を照合。
- [https://github.com/ollama/ollama/pull/20126](https://github.com/ollama/ollama/pull/20126) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] MLX追加PRのMerged状態を照合。
- [https://github.com/ollama/ollama/pull/20131](https://github.com/ollama/ollama/pull/20131) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] grounding追加PRのMerged状態を照合。

## 🆕 NEW · v0.40.20-rc3

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\] コミット641fe1bを指し、server: add molmo3 grounding support (#20131)と記載（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc3) 、取得日2026-12-06）。

**判定理由：** \[推論\] grounding対応は検討に値するが、正式版にも収録されているため実測は正式版へ集約できる（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc3) 、[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

**評価環境：** \[事実\] Molmo 3サーバーgroundingが対象で、正式版のMolmo 3対応環境はApple silicon（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] PR #20131はMergedで、マージコミットは641fe1b（[出典](https://github.com/ollama/ollama/pull/20131) 、取得日2026-12-06）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] RC単独の評価環境、ベンチマーク、独立性能再現、利用者実測、商用利用条件は未確認で、モデル固有項目は該当なし（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc3) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] 正式版で画像座標とgrounding出力を確認し、差分調査が必要な場合にRCと比較する（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/releases/tag/v0.40.20-rc3](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc3) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得して641fe1bとgrounding追加の記載を照合。
- [https://github.com/ollama/ollama/pull/20131](https://github.com/ollama/ollama/pull/20131) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] Mergedとマージコミットを照合。
- [https://github.com/ollama/ollama/releases/tag/v0.40.20](https://github.com/ollama/ollama/releases/tag/v0.40.20) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 正式版への収録とプラットフォーム条件を照合。

## 🆕 NEW · v0.40.20-rc2

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\] コミットb5f0eb2を指し、Add molmo3 model to MLX (#20126)と記載（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc2) 、取得日2026-12-06）。

**判定理由：** \[推論\] MLXでの新モデル対応には価値があるが、正式版への収録を確認したためRC個別の採用判断を保留する（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

**評価環境：** \[事実\] 対象バックエンドはMLXで、正式版のMolmo 3対応はApple silicon（[出典](https://github.com/ollama/ollama/pull/20126) 、[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] PR #20126はMergedで、マージコミットはb5f0eb2（[出典](https://github.com/ollama/ollama/pull/20126) 、取得日2026-12-06）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] RC単独の性能値、独立性能再現、利用者実測、LICENSE原文に基づく商用利用条件は未確認で、モデル固有項目は該当なし（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc2) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] 正式版でMLXのモデル読み込み、画像入力、生成結果、メモリを確認する（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/releases/tag/v0.40.20-rc2](https://github.com/ollama/ollama/releases/tag/v0.40.20-rc2) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してb5f0eb2とMLX追加の記載を照合。
- [https://github.com/ollama/ollama/pull/20126](https://github.com/ollama/ollama/pull/20126) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] Mergedとマージコミットを照合。
- [https://github.com/ollama/ollama/releases/tag/v0.40.20](https://github.com/ollama/ollama/releases/tag/v0.40.20) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 正式版収録とApple silicon条件を照合。

## 🆕 NEW · cmd: format model parameter count to 3 significant digits

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] ollama showのパラメータ数表示を有効数字3桁にし、general.parameter_countが利用できなければDetails.ParameterSizeへフォールバックする提案（[出典](https://github.com/ollama/ollama/pull/20201) 、取得日2026-12-06）。

**判定理由：** \[推論\] モデル規模表示の精度改善として価値があるが、推論速度や重み自体の変更とは判断しない（[出典](https://github.com/ollama/ollama/pull/20201) 、取得日2026-12-06）。

**評価環境：** \[事実\] 対象はCLIのクライアント側表示で、PRはOpen、マージと収録リリースは未確認（[出典](https://github.com/ollama/ollama/pull/20201) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は8.0Bに代わる8.03Bなどの表示例を記載（[出典](https://github.com/ollama/ollama/pull/20201) 、取得日2026-12-06）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] ベンチマーク、独立性能再現、利用者実測、LICENSE原文と商用利用条件は未確認で、モデル固有項目は該当なし（[出典](https://github.com/ollama/ollama/pull/20201) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] マージと収録版を追跡し、パラメータ数の欠落・ゼロ・整数値を含む表示を確認する（[出典](https://github.com/ollama/ollama/pull/20201) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/pull/20201](https://github.com/ollama/ollama/pull/20201) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してOpen状態、表示変更、フォールバックを照合。

## 🆕 NEW · model/parsers: trim whitespace after the thinking close tag when it arrives in a later chunk

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] thinking終了タグの後の空白が後続チャンクで届く場合も除去する修正案で、cogitoとdeepseek3パーサーの現状を説明（[出典](https://github.com/ollama/ollama/pull/20200) 、取得日2026-12-06）。

**判定理由：** \[推論\] ストリーミングのチャンク境界による出力差を抑える価値があるが、Draftのため修正済みとは扱わない（[出典](https://github.com/ollama/ollama/pull/20200) 、取得日2026-12-06）。

**評価環境：** \[事実\] 対象はモデル出力パーサーで、PRはDraft、マージと収録版は未確認（[出典](https://github.com/ollama/ollama/pull/20200) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 投稿者による現状説明では、終了タグ検出時にバッファ内に存在する空白だけが除去対象になる（[出典](https://github.com/ollama/ollama/pull/20200) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] 後続チャンクの空白処理に差が生じる不具合の報告であり、独立再現は未確認（[出典](https://github.com/ollama/ollama/pull/20200) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] ハードウェア別評価、性能値、独立性能再現、利用者実測、LICENSE原文と商用利用条件は未確認で、モデル固有項目は該当なし（[出典](https://github.com/ollama/ollama/pull/20200) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] 終了タグとUnicode空白の分割位置を変え、修正前後のストリーミング出力を比較する（[出典](https://github.com/ollama/ollama/pull/20200) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/pull/20200](https://github.com/ollama/ollama/pull/20200) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してDraft状態、対象パーサー、空白処理の不具合説明を照合。

## 🆕 NEW · cli: set thinking levels according to the model

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] CLIでモデルのthinking制御情報を保持し、モデルの対応能力に応じた制御へ変更する差分を確認（[出典](https://github.com/ollama/ollama/pull/20186/files) 、取得日2026-12-06）。

**判定理由：** \[推論\] モデルごとのthinking設定の整合性改善に価値があるが、未マージのため利用可能なリリース機能とは扱わない（[出典](https://github.com/ollama/ollama/pull/20186) 、取得日2026-12-06）。

**評価環境：** \[事実\] 対象はCLIで、PRはOpen、説明欄はNo description provided（[出典](https://github.com/ollama/ollama/pull/20186) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 差分にはThinkingControls、NoThinking、およびモデルのCapabilitiesを用いる処理がある（[出典](https://github.com/ollama/ollama/pull/20186/files) 、取得日2026-12-06）。

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] 収録リリース、実機評価、性能値、独立性能再現、利用者実測、LICENSE原文と商用利用条件は未確認で、モデル固有項目は該当なし（[出典](https://github.com/ollama/ollama/pull/20186) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] thinking非対応・真偽値対応・段階指定対応のモデルでCLI設定とAPI送信内容を確認し、収録版を追跡する（[出典](https://github.com/ollama/ollama/pull/20186/files) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/pull/20186](https://github.com/ollama/ollama/pull/20186) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してOpen状態と説明欄を照合。
- [https://github.com/ollama/ollama/pull/20186/files](https://github.com/ollama/ollama/pull/20186/files) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] thinking制御情報とCapabilitiesを利用するコード差分を照合。

## 🆕 NEW · apicompattest: test compatible endpoints with the same model outputs

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] 同じ疑似モデル出力をmessages、chat/completions、responsesの互換APIへ渡す共通テストの追加案（[出典](https://github.com/ollama/ollama/pull/20183) 、取得日2026-12-06）。

**判定理由：** \[推論\] thinking・本文・ツール呼び出しの変換回帰を検出する価値があり、実モデルの性能改善とは分けて評価する（[出典](https://github.com/ollama/ollama/pull/20183) 、取得日2026-12-06）。

**評価環境：** \[事実\] ストリームと非ストリームのAPIミドルウェアテストが対象で、PRはDraft、承認レビューはあるがマージされていない（[出典](https://github.com/ollama/ollama/pull/20183) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 投稿者は約2,400ケースを1秒未満で実行すると記載しているが、ハードウェアは未確認で、LLMの推論ベンチマークではない（[出典](https://github.com/ollama/ollama/pull/20183) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] 投稿者はthinkingの脱落、output_index再利用、ツール呼び出しを含むターンの本文脱落を既知失敗として列挙し、該当ケースをスキップすると説明（[出典](https://github.com/ollama/ollama/pull/20183) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] 収録リリース、独立性能再現、利用者実測、LICENSE原文と商用利用条件は未確認で、モデル固有項目は該当なし（[出典](https://github.com/ollama/ollama/pull/20183) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] マージと既知失敗の修正PRを追跡し、実APIでもthinking・本文・ツールイベント順序を照合する（[出典](https://github.com/ollama/ollama/pull/20183) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/pull/20183](https://github.com/ollama/ollama/pull/20183) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してDraft、共通テスト、投稿者の実行時間主張、既知失敗の記載を照合。

## 🆕 NEW · model/parsers: test Qwen3.5 thinking across chunk boundaries

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] Qwen3.5のthinking内のツール呼び出し例を誤抽出しないことを、チャンク境界を変えて確認する回帰テスト案（[出典](https://github.com/ollama/ollama/pull/20172) 、取得日2026-12-06）。

**判定理由：** \[推論\] ツール実行の正確性に関わるため監視価値があるが、テスト追加と依存するパーサー修正は区別する（[出典](https://github.com/ollama/ollama/pull/20172) 、取得日2026-12-06）。

**評価環境：** \[事実\] PRはOpenで、投稿者は#19705の6fc1ea3にテストを適用し、go test ./model/parsers -count=1で266ケースを含むスイートが通過したと報告（[出典](https://github.com/ollama/ollama/pull/20172) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 投稿者の報告はパーサーの回帰テストであり、独立したモデル性能再現には数えない（[出典](https://github.com/ollama/ollama/pull/20172) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] 投稿者は依存するパーサー修正が入るまでmainでは回帰テストが失敗する見込みと説明（[出典](https://github.com/ollama/ollama/pull/20172) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] 依存修正の最終状態、収録リリース、ハードウェア、推論性能、独立性能再現、利用者実測、商用利用条件は未確認で、モデル固有項目は該当なし（[出典](https://github.com/ollama/ollama/pull/20172) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] 依存修正と本PRのマージを確認し、thinkingにツール構文を含む実ストリームで誤実行が起きないか検証する（[出典](https://github.com/ollama/ollama/pull/20172) 、取得日2026-12-06）。

### 出典

- [https://github.com/ollama/ollama/pull/20172](https://github.com/ollama/ollama/pull/20172) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してOpen状態、修正依存、投稿者のテスト条件と266ケースの記載を照合。

## 🆕 NEW · Qwen/Qwen4-35B-A3B-FP8

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] Transformers形式のFP8量子化重みを公開し、規模は35B with 3B activated, plus 20B n-gram embedding and 2B MTPと記載（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) 、取得日2026-12-06）。

**判定理由：** \[推論\] 量子化によるメモリと品質の変化を確認する価値があり、別量子化の測定値をこのFP8版の性能として転用できない（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) 、取得日2026-12-06）。

**評価環境：** \[事実\] 投稿者はTransformers、vLLM、SGLang、TokenSpeed互換を主張するが、FP8固有のハードウェア別評価条件は未確認（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 公開重みURLは[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8)で、ライセンス表示はapache-2.0だが、このリポジトリのLICENSE原文は取得不能で商用利用可否は未確認（同URL、取得日2026-12-06）。
- \[事実\] ベンチマークは画像で掲載され、FP8固有の数値と評価条件の照合は未確認で、独立再現も未確認（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] 投稿者は互換Jinjaテンプレートで同じ整形テキストでもトークンIDが異なる可能性を記載（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] LICENSE原文、FP8固有のランタイム対応Issue・収録版、ベンダーベンチマーク値、独立再現、利用者実測は未確認（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) 、取得日2026-12-06）。
- \[事実\] 補助情報のパラメータ集計とカードの規模表記は集計範囲の照合が未確認のため、総数へ再計算せず原文表記を採用（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] LICENSEと対応バックエンドの収録版を確認し、非量子化版と同じ入力・thinking設定・並列数で品質、TTFT、生成速度、メモリを比較する（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してFP8重み公開、規模表記、互換性主張、ライセンス表示、トークナイザー注意点を照合。

## 🆕 NEW · Qwen/Qwen4-35B-A3B

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] 重みを公開し、規模は35B with 3B activated, plus 20B n-gram embedding and 2B MTPと記載し、公式FP8版も公開（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B) 、[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) 、取得日2026-12-06）。

**判定理由：** \[推論\] 新アーキテクチャと複数バックエンドでの動作報告に検討価値があり、量子化と推論方式を固定した実測が必要（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B) 、[出典](https://github.com/sfumato-ai/seppia) 、[出典](https://github.com/lulakien/qwen4-35b-a3b-2x3090) 、取得日2026-12-06）。

**評価環境：** \[事実\] 独立報告の一方はseppia/CUDA、RTX 4090、UD-IQ4_XS、ctx=32,768、tokens=256、temperature=0.0で、他方はRTX 3090を用いるvLLM TP2のW4A16構成（[出典](https://github.com/sfumato-ai/seppia) 、[出典](https://github.com/lulakien/qwen4-35b-a3b-2x3090) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 重みURLは[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B)で、LICENSE原文はApache License Version 2.0（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE) 、取得日2026-12-06）。
- \[推論\] LICENSEの利用・複製・派生物・再頒布の許諾に基づき商用利用は可能と判断するが、ライセンス提供、変更表示、通知保持などの条件に従う必要がある（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE) 、取得日2026-12-06）。
- \[事実\] Ollama v0.40.21が対応を案内し、モデル投稿者はTransformers、vLLM、SGLang、TokenSpeed互換を記載（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.21) 、[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B) 、取得日2026-12-06）。
- \[事実\] モデル提供者から独立した動作・速度報告は2ソースあり、この範囲では再現ありだが、公式品質ベンチマークの同条件再現ではない（[出典](https://github.com/sfumato-ai/seppia) 、[出典](https://github.com/lulakien/qwen4-35b-a3b-2x3090) 、取得日2026-12-06）。
- \[事実\] seppia投稿者はRTX 4090、UD-IQ4_XS、Plain、bf16 KVのHumanEvalコード生成で232.0 tok/sと報告し、別報告はstock baseline (MTP=1)、1 stream、greedy、prose / codeで180 / 203 tok/sと記載しており、異条件のため直接比較しない（[出典](https://github.com/sfumato-ai/seppia) 、[出典](https://github.com/lulakien/qwen4-35b-a3b-2x3090) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] 互換Jinjaテンプレートは参照トークナイザーとトークンIDが異なる可能性があると投稿者が記載（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B) 、取得日2026-12-06）。
- \[事実\] vLLM構成の独立投稿者はDFlash2の単一ストリーム値が受理長により±25%変動すると記載（[出典](https://github.com/lulakien/qwen4-35b-a3b-2x3090) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] 公式ベンチマーク画像の数値転記、同条件の独立品質再現、利用者実測、各エンジンの対応Issue・最小収録版は未確認（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B) 、取得日2026-12-06）。
- \[事実\] パラメータ集計範囲の照合は未確認で、名称の35Bを全構成要素を含む総数とは扱わない（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] 参照トークナイザー、量子化、重み、バックエンド版、thinking、入力長、生成長、並列数、投機デコードを固定し、品質と速度・メモリを比較する（[出典](https://huggingface.co/Qwen/Qwen4-35B-A3B) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得して公開重み、規模の内訳、互換性主張、トークナイザー注意点を照合。
- [https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 公式FP8重みの公開記載を照合。
- [https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] Apache License 2.0原文の許諾と再頒布条件を再確認。
- [https://github.com/ollama/ollama/releases/tag/v0.40.21](https://github.com/ollama/ollama/releases/tag/v0.40.21) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] Qwen4対応案内を照合。
- [https://github.com/sfumato-ai/seppia](https://github.com/sfumato-ai/seppia) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 独立したランタイム投稿者のRTX 4090、UD-IQ4_XS、Plainの232.0 tok/sと測定条件を照合。
- [https://github.com/lulakien/qwen4-35b-a3b-2x3090](https://github.com/lulakien/qwen4-35b-a3b-2x3090) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 独立したvLLM構成のW4A16、RTX 3090、TP2、stock baselineの180 / 203 tok/s、変動注意を照合。

## 🆕 NEW · google/medgemma-2-26B-A4B-it

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] 条件同意を要する重み公開で、仕様表はTotal Parameters 25.2B、3.8B activeと記載し、テキストと画像・動画等を入力する医療モデル（[出典](https://huggingface.co/google/medgemma-2-26B-A4B-it) 、取得日2026-12-06）。

**判定理由：** \[推論\] 医療マルチモーダル用途の候補として価値があるが、用途別評価とライセンス原文の確認を先行すべき（[出典](https://huggingface.co/google/medgemma-2-26B-A4B-it) 、取得日2026-12-06）。

**評価環境：** \[事実\] 投稿者の評価設定はtemperature=1.0、top_p=0.95、top_k=64で、評価用ハードウェアは未確認（[出典](https://huggingface.co/google/medgemma-2-26B-A4B-it) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 重み公開先は[出典](https://huggingface.co/google/medgemma-2-26B-A4B-it)で、ライセンス表示はhealth-ai-developer-foundationsだが、LICENSE原文は取得不能で商用利用可否は未確認（同URL、取得日2026-12-06）。
- \[事実\] ベンダー報告はMIMIC-CXRのMacro F1 (top 5 conditions)が89.8、CheXpert CXRの同指標が51.2で、独立再現は未確認（[出典](https://huggingface.co/google/medgemma-2-26B-A4B-it) 、取得日2026-12-06）。
- \[事実\] Ollama v0.40.20はMedGemma 2を案内するが、この26B版固有の対応条件までは未確認（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] ファイル取得には条件同意が必要で、公開ページの取得だけでは重みを利用できる状態を確認していない（[出典](https://huggingface.co/google/medgemma-2-26B-A4B-it) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] 商用利用条件、量子化版、モデル固有のランタイム対応Issue・収録版、独立再現、利用者実測は未確認（[出典](https://huggingface.co/google/medgemma-2-26B-A4B-it) 、取得日2026-12-06）。
- \[事実\] 補助情報のパラメータ集計と仕様表の集計範囲は未確認のため、仕様表の25.2Bと3.8B activeを原文どおり採用（[出典](https://huggingface.co/google/medgemma-2-26B-A4B-it) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] LICENSE原文と重み取得条件を確認し、医療画像の前処理、データ分割、生成設定、評価指標、ハードウェアを固定した再現計画を作る（[出典](https://huggingface.co/google/medgemma-2-26B-A4B-it) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/google/medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してゲート条件、仕様表、ライセンス表示、画像評価値、サンプリング設定を照合。
- [https://github.com/ollama/ollama/releases/tag/v0.40.20](https://github.com/ollama/ollama/releases/tag/v0.40.20) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] MedGemma 2の利用案内を照合し、サイズ固有の対応保証とは区別。

## 🆕 NEW · google/medgemma-2-E4B-it

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\] 条件同意を要する重み公開で、denseモデルの規模は~8B including per-layer embeddings、4.5B effectiveと記載し、音声入力にも対応（[出典](https://huggingface.co/google/medgemma-2-E4B-it) 、取得日2026-12-06）。

**判定理由：** \[推論\] 医療音声と画像・文書を同じモデルで扱う価値があるが、音声認識品質と用途別の回帰を確認する必要がある（[出典](https://huggingface.co/google/medgemma-2-E4B-it) 、取得日2026-12-06）。

**評価環境：** \[事実\] 音声評価はMSEBフレームワークを使用し、評価設定はtemperature=1.0、top_p=0.95、top_k=64で、ハードウェアは未確認（[出典](https://huggingface.co/google/medgemma-2-E4B-it) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 重み公開先は[出典](https://huggingface.co/google/medgemma-2-E4B-it)で、ライセンス表示はhealth-ai-developer-foundationsだが、LICENSE原文は取得不能で商用利用可否は未確認（同URL、取得日2026-12-06）。
- \[事実\] ベンダー報告の音声WER (%)は内部radiology dictationで10.6、Eye Gazeで7.3で、同表のMedASRはそれぞれ5.4、5.2（[出典](https://huggingface.co/google/medgemma-2-E4B-it) 、取得日2026-12-06）。
- \[事実\] Ollama v0.40.20はMedGemma 2を案内するが、E4Bの音声経路を含む対応範囲は未確認（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] 投稿者の音声評価表では上記タスクのWERがMedASRより高く、音声入力対応だけから専用認識モデルを上回るとは判断できない（[出典](https://huggingface.co/google/medgemma-2-E4B-it) 、取得日2026-12-06）。
- \[事実\] 投稿者は供給された音声を処理する機能であり、ライブ録音やストリーミングマイク取得を含まないと記載（[出典](https://huggingface.co/google/medgemma-2-E4B-it) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] LICENSE原文、量子化版、音声を含むランタイム対応Issue・収録版、独立再現、利用者実測は未確認（[出典](https://huggingface.co/google/medgemma-2-E4B-it) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] LICENSEを確認し、同一音声・正規化・WER算定で専用ASRと比較し、画像・文書処理とは分けて遅延とメモリを測る（[出典](https://huggingface.co/google/medgemma-2-E4B-it) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得してゲート条件、規模、音声入力、MSEB評価、WER、生成設定、音声機能の範囲を照合。
- [https://github.com/ollama/ollama/releases/tag/v0.40.20](https://github.com/ollama/ollama/releases/tag/v0.40.20) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] MedGemma 2の案内を照合し、音声対応の証明とは区別。

## 🆕 NEW · microsoft/Sico-GUI-9B

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] Android画面から構造化アクションを生成するGUIエージェントの重みを公開し、カードの規模表記は9B（[出典](https://huggingface.co/microsoft/Sico-GUI-9B) 、取得日2026-12-06）。

**判定理由：** \[推論\] Androidタスク成功率の改善主張に検討価値があり、実際のアプリと画面条件で動作確認が必要（[出典](https://huggingface.co/microsoft/Sico-GUI-9B) 、取得日2026-12-06）。

**評価環境：** \[事実\] 投稿者はAndroidWorldの116 tasks、最終チェックポイントのthree evaluation runsの平均を報告し、全報告結果でvLLM 0.24.0とTransformers 5.12.1を使用（[出典](https://huggingface.co/microsoft/Sico-GUI-9B) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 重みURLは[出典](https://huggingface.co/microsoft/Sico-GUI-9B)で、MIT表記を確認したがLICENSE原文は取得不能で商用利用可否は未確認（同URL、取得日2026-12-06）。
- \[事実\] 投稿者のAndroidWorld Task success rate (%)はBase 45.4、Sico-GUI 61.5、Δ +16.1で、独立再現は未確認（[出典](https://huggingface.co/microsoft/Sico-GUI-9B) 、取得日2026-12-06）。
- \[事実\] 投稿者の提供手順はbf16対応GPUとvLLMを使用し、学習用H20の記載は推論評価GPUの特定には使えない（[出典](https://huggingface.co/microsoft/Sico-GUI-9B) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] AndroidWorld以外のアプリ・実機では未評価で、多段階タスクの誤り蓄積や未完了を完了と報告する可能性を投稿者が記載（[出典](https://huggingface.co/microsoft/Sico-GUI-9B) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] LICENSE原文、量子化版、MoE活性数、推論評価GPU、対応ランタイムのIssue・収録リリース、独立再現、利用者実測は未確認（[出典](https://huggingface.co/microsoft/Sico-GUI-9B) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] LICENSEを確認し、公式system promptと同じAndroidWorld条件を固定して成功率、行動誤り、タスク遅延、メモリを検証する（[出典](https://huggingface.co/microsoft/Sico-GUI-9B) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/microsoft/Sico-GUI-9B](https://huggingface.co/microsoft/Sico-GUI-9B) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得して重み公開、9B、MIT表示、61.5、評価回数、ランタイム版、限界を照合。

## 🆕 NEW · microsoft/Sico-GUI-4B

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] Android向けマルチモーダルGUIエージェントの重みを公開し、カードの規模表記は4B（[出典](https://huggingface.co/microsoft/Sico-GUI-4B) 、取得日2026-12-06）。

**判定理由：** \[推論\] Android操作の成功率改善を主張しており、用途を固定した品質・遅延・メモリ測定の価値がある（[出典](https://huggingface.co/microsoft/Sico-GUI-4B) 、取得日2026-12-06）。

**評価環境：** \[事実\] AndroidWorldの116 tasks、three evaluation runsの平均で、投稿者はvLLM 0.24.0とTransformers 5.12.1を使用（[出典](https://huggingface.co/microsoft/Sico-GUI-4B) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 重みURLは[出典](https://huggingface.co/microsoft/Sico-GUI-4B)で、MIT表記を確認したがLICENSE原文は取得不能で商用利用可否は未確認（同URL、取得日2026-12-06）。
- \[事実\] 投稿者のAndroidWorld Task success rate (%)はBase 37.4、Sico-GUI 54.3、Δ +17.0で、丸め値から差分を再計算せず原文どおり転記（[出典](https://huggingface.co/microsoft/Sico-GUI-4B) 、取得日2026-12-06）。
- \[事実\] 投稿者のvLLM手順はbf16を扱えるGPU、max-model-len 65536、enable_thinking=trueを使用（[出典](https://huggingface.co/microsoft/Sico-GUI-4B) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] 評価のAndroidWorld限定、多段階タスクの変動と誤完了報告を限界として記載（[出典](https://huggingface.co/microsoft/Sico-GUI-4B) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] LICENSE原文、量子化版、MoE活性数、評価GPU、ランタイム対応Issue・収録版、独立再現、利用者実測は未確認（[出典](https://huggingface.co/microsoft/Sico-GUI-4B) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] LICENSEを確認し、公式system prompt、アプリ状態、乱数条件、評価回数を固定して成功率と動作コストを検証する（[出典](https://huggingface.co/microsoft/Sico-GUI-4B) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/microsoft/Sico-GUI-4B](https://huggingface.co/microsoft/Sico-GUI-4B) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得して4B、MIT表示、54.3と原文のΔ、評価条件、vLLM手順、限界を照合。

## 🆕 NEW · microsoft/Sico-GUI-2B

**🟡 保留** · 検証不能

### A. 更新内容と判定

\[事実\] 候補リポジトリのページとREADMEを取得できず、この候補自身の公開内容は未確認（[出典](https://huggingface.co/microsoft/Sico-GUI-2B) 、取得日2026-12-06）。

**判定理由：** \[推論\] 一次ソースを取得できないため保留し、他サイズのカードや補助情報から検証完了とは判断しない（[出典](https://huggingface.co/microsoft/Sico-GUI-2B) 、取得日2026-12-06）。

**評価環境：** \[事実\] この候補自身のハードウェア、バックエンド、評価条件は取得不能により未確認（[出典](https://huggingface.co/microsoft/Sico-GUI-2B) 、取得日2026-12-06）。

### B. 性能報告と再現状況

未確認

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] 重みの公開状態、LICENSE原文と商用利用可否、パラメータ数と活性数、量子化版、対応ランタイム、ベンダー性能値、独立再現、利用者実測は未確認（[出典](https://huggingface.co/microsoft/Sico-GUI-2B) 、取得日2026-12-06）。
- \[事実\] ページとresolve/main/README.mdの取得に失敗しており、取得不能を公開取り下げの証拠とは扱わない（[出典](https://huggingface.co/microsoft/Sico-GUI-2B/resolve/main/README.md) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] リポジトリとREADME、LICENSEを再取得できてから仕様・評価条件を確認する（[出典](https://huggingface.co/microsoft/Sico-GUI-2B) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/microsoft/Sico-GUI-2B](https://huggingface.co/microsoft/Sico-GUI-2B) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得を試行したが本文を取得できず、仕様の根拠として採用していない。

## 🆕 NEW · microsoft/Sico-GUI-0.8B

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] Android GUIエージェントの重みを公開し、カードの規模表記は0.8B（[出典](https://huggingface.co/microsoft/Sico-GUI-0.8B) 、取得日2026-12-06）。

**判定理由：** \[推論\] 小規模モデルでのAndroid操作能力を確認する価値があり、サイズから速度や搭載可能環境を推測せず実測する（[出典](https://huggingface.co/microsoft/Sico-GUI-0.8B) 、取得日2026-12-06）。

**評価環境：** \[事実\] 投稿者はAndroidWorldの116 tasks、three evaluation runsの平均、vLLM 0.24.0、Transformers 5.12.1を使用（[出典](https://huggingface.co/microsoft/Sico-GUI-0.8B) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 重みURLは[出典](https://huggingface.co/microsoft/Sico-GUI-0.8B)で、MIT表示を確認したがLICENSE原文は取得不能で商用利用可否は未確認（同URL、取得日2026-12-06）。
- \[事実\] 投稿者のAndroidWorld Task success rate (%)はBase 12.4、Sico-GUI 29.0、Δ +16.7で、差分は原文どおり転記（[出典](https://huggingface.co/microsoft/Sico-GUI-0.8B) 、取得日2026-12-06）。
- \[事実\] 投稿者の利用手順はbf16対応GPUと公式system promptを用いるvLLM構成（[出典](https://huggingface.co/microsoft/Sico-GUI-0.8B) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] AndroidWorld以外は未評価で、画面の誤読、多段階の誤り蓄積、誤完了報告の可能性を記載（[出典](https://huggingface.co/microsoft/Sico-GUI-0.8B) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] LICENSE原文、量子化版、MoE活性数、推論評価GPU、ランタイム対応Issue・収録版、独立再現、利用者実測は未確認（[出典](https://huggingface.co/microsoft/Sico-GUI-0.8B) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] LICENSEを確認し、同一Android環境で成功率、行動回数、誤操作、遅延とメモリを測定する（[出典](https://huggingface.co/microsoft/Sico-GUI-0.8B) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/microsoft/Sico-GUI-0.8B](https://huggingface.co/microsoft/Sico-GUI-0.8B) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得して0.8B、MIT表示、29.0と原文のΔ、評価条件、vLLM利用条件、限界を照合。

## 🆕 NEW · allenai/Molmo3-8B

**🟢 要実測** · 検証完了

### A. 更新内容と判定

\[事実\] Molmo3-8Bの重みを公開し、空間・3D理解、pointing、segmentationを扱うマルチモーダルモデルとして案内（[出典](https://huggingface.co/allenai/Molmo3-8B) 、取得日2026-12-06）。

**判定理由：** \[推論\] 空間理解機能と具体的な推論測定の報告に価値があるが、商用利用条件、長動画の回帰、実装差を確認する必要がある（[出典](https://huggingface.co/allenai/Molmo3-8B) 、取得日2026-12-06）。

**評価環境：** \[事実\] 投稿者の推論速度報告は自前vLLM実装、one H100、32 concurrent requestsで、画像入力の処理時間を提示（[出典](https://huggingface.co/allenai/Molmo3-8B) 、取得日2026-12-06）。

### B. 性能報告と再現状況

- \[事実\] 重みURLは[出典](https://huggingface.co/allenai/Molmo3-8B)で、Apache 2.0表示を確認したがLICENSE原文は取得不能で商用利用可否は未確認（同URL、取得日2026-12-06）。
- \[事実\] 投稿者の品質評価はDepth-Evalのδ1.25が83.0、NYUv2の&lt; 11.25°が67.8で、同じ評価の独立再現は未確認（[出典](https://huggingface.co/allenai/Molmo3-8B) 、取得日2026-12-06）。
- \[事実\] 投稿者の速度報告は画像要求1.5–4.5 seconds、最初のトークンまで0.35–0.55 secondsで、利用者の実測ではない（[出典](https://huggingface.co/allenai/Molmo3-8B) 、取得日2026-12-06）。
- \[事実\] Ollama v0.40.20はMolmo 3をApple siliconでサポートし、MLX追加PRとgrounding追加PRはいずれもMerged（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、[出典](https://github.com/ollama/ollama/pull/20126) 、[出典](https://github.com/ollama/ollama/pull/20131) 、取得日2026-12-06）。

### C. 負の情報

- \[事実\] 投稿者は長文脈学習段階を省いたことによる長動画性能低下を説明し、Long video QA avg.はMolmo2-8B 64.1に対してMolmo3-8B 62.5（[出典](https://huggingface.co/allenai/Molmo3-8B) 、取得日2026-12-06）。
- \[事実\] カードは研究・教育用途を意図すると記載し、学習元にacademic and non-commercial research use onlyのデータが含まれるとして確認を求めている（[出典](https://huggingface.co/allenai/Molmo3-8B) 、取得日2026-12-06）。
- \[事実\] Ollamaの当該版では他プラットフォーム対応が今後とされる（[出典](https://github.com/ollama/ollama/releases/tag/v0.40.20) 、取得日2026-12-06）。

### D. 未確認事項

- \[事実\] LICENSE原文と商用利用条件、正確な総パラメータ数・活性数、量子化版、独立性能再現、利用者実測、vLLM対応の正式収録版は未確認（[出典](https://huggingface.co/allenai/Molmo3-8B) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] LICENSEとデータ由来条件を確認し、画像解像度、動画フレーム数、出力モード、並列数を固定してgrounding品質・遅延・メモリと長動画回帰を測る（[出典](https://huggingface.co/allenai/Molmo3-8B) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/allenai/Molmo3-8B](https://huggingface.co/allenai/Molmo3-8B) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得して重み、品質表、H100推論条件、速度報告、長動画回帰、データ由来の利用注意を照合。
- [https://github.com/ollama/ollama/releases/tag/v0.40.20](https://github.com/ollama/ollama/releases/tag/v0.40.20) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] Molmo 3対応とApple silicon条件を照合。
- [https://github.com/ollama/ollama/pull/20126](https://github.com/ollama/ollama/pull/20126) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] MLX追加のMerged状態を照合。
- [https://github.com/ollama/ollama/pull/20131](https://github.com/ollama/ollama/pull/20131) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] grounding追加のMerged状態を照合。

## 🆕 NEW · allenai/vernier

**🟡 保留** · 検証不能

### A. 更新内容と判定

\[事実\] リポジトリ、README、モデルAPIを取得できず、更新内容は未確認（[出典](https://huggingface.co/allenai/vernier) 、取得日2026-12-06）。

**判定理由：** \[推論\] 一次ソース本文が取得不能のため分類判断を保留し、名称や補助情報から用途・仕様を推定しない（[出典](https://huggingface.co/allenai/vernier) 、取得日2026-12-06）。

**評価環境：** \[事実\] ハードウェア、バックエンド、評価条件は取得不能により未確認（[出典](https://huggingface.co/allenai/vernier) 、取得日2026-12-06）。

### B. 性能報告と再現状況

未確認

### C. 負の情報

今回確認した範囲では該当情報なし。網羅的な不存在の確認ではありません。

### D. 未確認事項

- \[事実\] 重み公開、LICENSE原文と商用利用可否、パラメータ数・活性数、量子化版、ランタイム対応、ベンダー性能値、独立再現、利用者実測は未確認（[出典](https://huggingface.co/allenai/vernier) 、取得日2026-12-06）。
- \[事実\] 取得不能は公開取り下げやライセンス変更の証拠ではなく、その有無も未確認（[出典](https://huggingface.co/allenai/vernier) 、取得日2026-12-06）。

### E. 次の確認

\[推論\] リポジトリ本文、ファイル一覧、READMEとLICENSEを再取得してから対象範囲と検討価値を判断する（[出典](https://huggingface.co/allenai/vernier) 、取得日2026-12-06）。

### 出典

- [https://huggingface.co/allenai/vernier](https://huggingface.co/allenai/vernier) · 確認 2026-12-06T03:33:25+00:00 — \[事実\] 再取得を試行したが本文を取得できず、公開仕様の根拠として採用していない。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
