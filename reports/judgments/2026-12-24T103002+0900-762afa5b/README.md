# 検証レポート

**更新：2026-12-24 10:30:50 JST**

[最新の検証](../../README.md)

## New · model/parsers: handle colons in quoted olmo3 object keys

**🟡 保留** · 検証完了

### A. 更新内容と判定

ollamaのolmo3パーサ(parseOlmo3Object)で、引用符付きキー内のコロン(例: ":path")をキー/値セパレータと誤認しslice bounds out of range \[1:0\]でパニックする不具合を修正するPR。既存の引用符付き文字列パーサでキーを走査する。Fixes #20449。未マージ(open)。

**判定理由：** \[事実\] 2026-12-23T09:38:03Z作成、更新2026-12-23T15:06:32Z、state=open、merged=false(2ファイル、+47/-2)。\[推論\] olmo3のtool/function call出力パース時のパニック修正であり有用性はあるが、未マージかつコメント・レビュー0件のため現時点では保留とする。

**評価環境：** Go単体テスト(go test ./model/parsers, ./model/renderers)。GPU・CPU推論速度の測定なし。

### B. 性能報告と再現状況

- \[事実\] 投稿者(Twiink)は、TestOlmo3Parser_QuotedKeyWithColonを追加し、未修正のベースラインでパニックすることと修正後に通過すること、go test ./model/parsers -count=1、go test ./model/renderers -count=1、go vet ./model/parsers、git diff --checkを実行したと記載している([出典](https://github.com/ollama/ollama/pull/20842))。
- \[事実\] 第三者による性能再現は確認していない(未調査)。

### C. 負の情報

- 未マージ(open)でリリース未収録。AI支援で作成された旨の記載あり。

### D. 未確認事項

- マージ予定・収録リリースバージョンは未確認。
- 第三者による再現・レビュー結果は未確認。
- モデル重みURL・ライセンス・パラメータ数等のモデル固有項目はランタイムPRのため該当なし。

### E. 次の確認

PRのマージ可否および関連Issue #20449の対応状況、リリース収録後に必要であればolmo3のfunction call動作を確認する。

### 出典

- [https://github.com/ollama/ollama/pull/20842](https://github.com/ollama/ollama/pull/20842) · 確認 2026-12-24T10:30:23+09:00 — PR #20842がopen(未マージ)、2ファイル変更(+47/-2)、コメント0・レビューコメント0、parseOlmo3Objectの引用符付きキー内コロンによるパニック修正(Fixes #20449)であることを確認。

## New · \[Model Support\] GLM-5.4

**🔵 要検討** · 検証完了

### A. 更新内容と判定

vLLMにGLM-5.4(26 prelude, 28 looped twice, 24 coda layers、DSA sparse MLA、vision encoder、MTP head)のサポートを追加する大型PR(128ファイル、+28464/-216)。ネイティブMXFP8チェックポイント読み込み、FlashInfer sparse MLA(NVFP4 KV)、専用TP decodeパス、PCP/DCP・パイプライン並列prefill、NIXL xPyD・Mooncake Store P/Dサポート、DP+EP向けMegaMoEを含む。未マージ(open)。

**判定理由：** \[事実\] 2026-12-23T13:30:44Z作成、state=open、merged=false、128ファイル変更(+28464/-216)、needs-rebaseラベルあり。\[推論\] 新規モデルGLM-5.4およびMXFP8/NVFP4 KV/P/D分離等の主要機能を含む大型対応PRであり動向として注視する価値があるが、未マージ・コンフリクトあり・本文未整備のため要検討とする。

**評価環境：** PR本文に評価環境・ベンチマーク記載なし。ラベルにnvidia、quantization、multi-modality、speculative-decoding、kv-connector、mooncake、nixl等が付与されている。

### B. 性能報告と再現状況

- \[事実\] 投稿者(JaredforReal)はPR本文でGLM-5.4の構成(26 prelude, 28 looped twice, 24 coda layers、DSA sparse MLA、vision encoder、MTP head)と実装機能(MXFP8、FlashInfer sparse MLA with NVFP4 KV、TP decode、PCP/DCP、PP prefill、NIXL xPyD、Mooncake Store P/D、MegaMoE)を記載しているが、Motivation/Modifications/Result欄は空である([出典](https://github.com/vllm-project/vllm/pull/77220))。
- \[事実\] 第三者による性能再現は確認していない(未調査)。

### C. 負の情報

- 未マージ(open)かつneeds-rebaseラベルが付与されており、mergify\[bot\]がマージコンフリクトを報告している。
- PR本文のMotivation/Modifications/Result欄およびチェックリストが未記入・未チェックである。

### D. 未確認事項

- GLM-5.4の重み公開有無・URL、ライセンス名・商用利用可否、総パラメータ数・活性パラメータ数、量子化版ラインナップはPRから未確認。
- PRのCI結果・ベンチマーク値・第三者再現は未確認。
- マージ予定・収録リリースは未確認。

### E. 次の確認

リベース・コンフリクト解消とPR本文・テスト結果の追記を待ち、あわせてGLM-5.4の重み公開有無・ライセンス原文・パラメータ数・ベンチマーク情報を一次ソースで確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/77220](https://github.com/vllm-project/vllm/pull/77220) · 確認 2026-12-24T10:30:23+09:00 — PR #77220がopen(未マージ)、needs-rebaseラベルあり、128ファイル変更(+28464/-216)、GLM-5.4モデルサポートとMXFP8/FlashInfer sparse MLA/NVFP4 KV/NIXL xPyD/Mooncake Store P/D/MegaMoE追加の記載を確認。

## New · \[Bugfix\]\[Model\] Load Gemma 3 text classification checkpoints

**🔵 要検討** · 検証完了

### A. 更新内容と判定

Transformersで保存されたGemma 3テキスト分類モデル(Gemma3TextForSequenceClassification)がvLLMでロードできない不具合の修正PR(6ファイル、+47/-0)。Gemma3TextForSequenceClassificationをas_seq_cls_model(Gemma3ForCausalLM)として登録し、Gemma3TextModelConfigを割り当てることでEmbeddingGemma由来モデル等の双方向注意にも対応させる。未マージ(open)。

**判定理由：** \[事実\] 2026-12-23T14:57:29Z作成、state=open、merged=false、6ファイル変更(+47/-0)、ラベルbug/documentation/pooling。\[推論\] 既存チェックポイントのロード不可および双方向注意が効かず誤ったスコアを返す問題に対する的確なバグ修正であり、分類用途での価値が高いため要検討とする。

**評価環境：** Transformersとのロジット比較検証(最大4,003トークン、CrossGemma-sts-300mは416トークン)。詳細ハードウェア・バックエンドは本文省略部分で未確認。

### B. 性能報告と再現状況

- \[事実\] 投稿者(UtkarshMidha)は、Hub上に44件・月間約60,000ダウンロードのGemma 3テキスト分類モデルがあり、mainではValueErrorでロードできないと報告している([出典](https://github.com/vllm-project/vllm/pull/77251))。
- \[事実\] 投稿者は、修正後に15テキスト(最大4,003トークン、CrossGemma-sts-300mは416トークン)でTransformersとロジットを比較したとPR本文に記載している([出典](https://github.com/vllm-project/vllm/pull/77251))。
- \[事実\] 第三者による性能再現は確認していない(未調査)。

### C. 負の情報

- 未マージ(open)で、github-actions\[bot\]によるとデフォルトではフルCIが実行されない。

### D. 未確認事項

- PR本文のロジット比較表の後半数値は切り詰めのため未確認。
- CI実行結果・マージ予定・収録リリースは未確認。
- 第三者による再現は未確認。

### E. 次の確認

PRのレビュー・CI結果・マージ・収録リリースを確認し、必要に応じて分類タスクでの精度・互換性を検証する。

### 出典

- [https://github.com/vllm-project/vllm/pull/77251](https://github.com/vllm-project/vllm/pull/77251) · 確認 2026-12-24T10:30:32+09:00 — PR #77251がopen(未マージ)、6ファイル変更(+47/-0)、Gemma3TextForSequenceClassificationの登録とGemma3TextModelConfig適用によるロード失敗・双方向注意問題の修正であることを確認。

## New · ui: keep the quantizer badge visible during model downloads

**🔴 対象外** · 検証完了

### A. 更新内容と判定

llama.cppのUIで、モデルダウンロード進捗の更新時にアバターがベースモデル組織を再取得して量子化バッジが一時的に消える問題と、ダウンロード項目が重複表示されうる問題を修正するPR。未マージ(open)。

**判定理由：** \[事実\] 2026-12-23T09:30:16Z作成、state=open、merged=false、UIのダウンロード中バッジ表示修正。\[推論\] LLMの品質・速度・メモリ・新機能・推論不具合修正のいずれにも影響しない軽微なUI修正のため対象外とする。

**評価環境：** Chromiumブラウザテスト(UI単体/E2E)。推論バックエンド・性能測定なし。

### B. 性能報告と再現状況

- \[事実\] 投稿者は、2件の同時ダウンロードや順序確認などのUIテストを実施し、関連する7つのブラウザスイート全35テストがChromiumで通過したと記載している([出典](https://github.com/ggml-org/llama.cpp/pull/35665))。
- \[事実\] 第三者による性能再現は確認していない(該当なし)。

### C. 負の情報

- 未マージ(open)。

### D. 未確認事項

- マージ予定・収録リリースは未確認。
- モデル固有項目はUI修正PRのため該当なし。

### E. 次の確認

推論エンジン・モデル対応に影響しないUI表示修正のため追加対応不要。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/35665](https://github.com/ggml-org/llama.cpp/pull/35665) · 確認 2026-12-24T10:30:23+09:00 — PR #35665がopen(未マージ)、UI上のモデルダウンロード時の量子化バッジ表示維持に関する修正であることを確認。

## New · ui: fix invalid max-width calc on the phone model selector

**🔴 対象外** · 検証完了

### A. 更新内容と判定

llama.cppのUI(ModelsSelector.svelte)で、モバイル画面幅向けのmax-width指定calc(100vw-4rem)に演算子前後の空白がなく無効なCSS宣言になっていた不具合を修正するPR(2ファイル、+61/-2)。Fixes #35647。未マージ(open)。

**判定理由：** \[事実\] 2026-12-23T09:45:12Z作成、state=open、merged=false、2ファイル変更(+61/-2)、ラベルserver/ui。\[推論\] モバイルUIのCSS修正であり、LLMの品質・速度・メモリ・新機能・推論不具合修正のいずれにも影響しないため対象外とする。

**評価環境：** Chromiumブラウザテスト(vitest, 375x667)。推論バックエンド・性能測定なし。

### B. 性能報告と再現状況

- \[事実\] 投稿者(lurui1997)は、375x667のChromiumテスト(vitest --project=client --run tests/client/models-selector-)で4ファイル10テストが通過し、prettier/eslintも問題なかったと記載している([出典](https://github.com/ggml-org/llama.cpp/pull/35667))。
- \[事実\] 第三者による性能再現は確認していない(該当なし)。

### C. 負の情報

- 未マージ(open)。AI支援(Grok Bot)で作成された旨の記載あり。

### D. 未確認事項

- マージ予定・収録リリースは未確認。
- モデル固有項目はUI修正PRのため該当なし。

### E. 次の確認

推論エンジン・モデル対応に影響しないCSS修正のため追加対応不要。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/35667](https://github.com/ggml-org/llama.cpp/pull/35667) · 確認 2026-12-24T10:30:23+09:00 — PR #35667がopen(未マージ)、2ファイル変更(+61/-2)、ModelsSelector.svelteのcalc(100vw-4rem)の空白欠落修正(Fixes #35647)であることを確認。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
