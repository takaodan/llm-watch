# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-24 10:30:50 | 2026-12-24T10:30:32+09:00 | 2026-12-24T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 2件 | 0件 | 1件 | 2件 |

5件の未マージGitHub PRを一次ソースで確認した。要検討はvLLMのGLM-5.4対応(#77220、コンフリクトあり・本文未整備)とGemma 3テキスト分類モデルロード修正(#77251)の2件、保留はollamaのolmo3パーサ修正(#20842)の1件、対象外はllama.cppのUI修正(#35665, #35667)の2件である。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [model/parsers: handle colons in quoted olmo3 object keys](https://github.com/ollama/ollama/pull/20842) | ollamaのolmo3パーサ(parseOlmo3Object)で、引用符付きキー内のコロン(例: ":path")をキー/値セパレータと誤認しslice bounds out of range \[1:0\]でパニックする不具合を修正するPR。既存の引用符付き文字列パーサでキーを… | 🟡 保留 | Go単体テスト(go test ./model/parsers, ./model/renderers)。GPU・CPU推論速度の測定なし。 |
| New [\[Model Support\] GLM-5.4](https://github.com/vllm-project/vllm/pull/77220) | vLLMにGLM-5.4(26 prelude, 28 looped twice, 24 coda layers、DSA sparse MLA、vision encoder、MTP head)のサポートを追加する大型PR(128ファイル、+28464/-216)。ネイティブMXF… | 🔵 要検討 | PR本文に評価環境・ベンチマーク記載なし。ラベルにnvidia、quantization、multi-modality、speculative-decoding、kv-connector、moonca… |
| New [\[Bugfix\]\[Model\] Load Gemma 3 text classification checkpoints](https://github.com/vllm-project/vllm/pull/77251) | Transformersで保存されたGemma 3テキスト分類モデル(Gemma3TextForSequenceClassification)がvLLMでロードできない不具合の修正PR(6ファイル、+47/-0)。Gemma3TextForSequenceClassificati… | 🔵 要検討 | Transformersとのロジット比較検証(最大4,003トークン、CrossGemma-sts-300mは416トークン)。詳細ハードウェア・バックエンドは本文省略部分で未確認。 |
| New [ui: keep the quantizer badge visible during model downloads](https://github.com/ggml-org/llama.cpp/pull/35665) | llama.cppのUIで、モデルダウンロード進捗の更新時にアバターがベースモデル組織を再取得して量子化バッジが一時的に消える問題と、ダウンロード項目が重複表示されうる問題を修正するPR。未マージ(open)。 | 🔴 対象外 | Chromiumブラウザテスト(UI単体/E2E)。推論バックエンド・性能測定なし。 |
| New [ui: fix invalid max-width calc on the phone model selector](https://github.com/ggml-org/llama.cpp/pull/35667) | llama.cppのUI(ModelsSelector.svelte)で、モバイル画面幅向けのmax-width指定calc(100vw-4rem)に演算子前後の空白がなく無効なCSS宣言になっていた不具合を修正するPR(2ファイル、+61/-2)。Fixes #35647。未マ… | 🔴 対象外 | Chromiumブラウザテスト(vitest, 375x667)。推論バックエンド・性能測定なし。 |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-24T103002+0900-762afa5b/README.md)**

- **model/parsers: handle colons in quoted olmo3 object keys：** 未確認 — マージ予定・収録リリースバージョンは未確認。／第三者による再現・レビュー結果は未確認。／モデル重みURL・ライセンス・パラメータ数等のモデル固有項目はランタイムPRのため該当なし。
- **\[Model Support\] GLM-5.4：** 未確認 — GLM-5.4の重み公開有無・URL、ライセンス名・商用利用可否、総パラメータ数・活性パラメータ数、量子化版ラインナップはPRから未確認。／PRのCI結果・ベンチマーク値・第三者再現は未確認。／マージ予定・収録リリースは未確認。
- **\[Bugfix\]\[Model\] Load Gemma 3 text classification checkpoints：** 未確認 — PR本文のロジット比較表の後半数値は切り詰めのため未確認。／CI実行結果・マージ予定・収録リリースは未確認。／第三者による再現は未確認。
- **ui: keep the quantizer badge visible during model downloads：** 未確認 — マージ予定・収録リリースは未確認。／モデル固有項目はUI修正PRのため該当なし。
- **ui: fix invalid max-width calc on the phone model selector：** 未確認 — マージ予定・収録リリースは未確認。／モデル固有項目はUI修正PRのため該当なし。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
