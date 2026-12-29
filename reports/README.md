# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| レポート更新日時（JST） | 出典の最終確認日時（JST） | 最新の検知日時（JST） |
| --- | --- | --- |
| 2026-12-29 10:30:55 | 2026-12-29T10:30:22+09:00 | 2026-12-29T00:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 2件 | 2件 | 0件 | 1件 |

ggml-org/llama.cppのリリース4件と未マージPR 1件を検証した。b13755（PLaMo 2のssm_out NaN修正）とb13758（MoE向けdisk-backed host cache追加）は「要実測」、b13753（DistilBERT分類のReLU修正、既存GGUFは再変換が必要）と未マージPR #36127（K-quant極小スケールのfp16ゼロ丸め修正）は「要検討」、b13754（CUDA MMVQ設定のリファクタリング）は現時点で挙動変化を意図しないため「対象外」と判定した。全候補で第三者による再現は未確認。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [b13755](https://github.com/ggml-org/llama.cpp/releases/tag/b13755) | PR #35798を収録したリリース。PLaMo 2のMamba出力射影（ssm_out）について、F16または量子化重みのときに各トークン入力を平均絶対値（最小1にクランプ）で除算し、演算後に乗算し直すことでNaN発生を防ぐ。F32/BF16重みは従来グラフを維持。 | 🟢 要実測 | 投稿者の検証環境: Intel Xeon Silver 4210、NVIDIA L40S（CUDA）、対象モデル pfnet/plamo-2-1b。比較基準: master (3eb48dc7e)。 |
| New [b13758: llama_moe_cache: add disk-backed host cache (#33248)](https://github.com/ggml-org/llama.cpp/releases/tag/b13758) | PR #33248を収録したリリース。MoEのrouted experts向けに、モデルファイルとデバイスキャッシュの間にホストRAM階層（GGUF -&gt; host tier -&gt; device cache）を追加。サイズは--moe-cache-host-mibまたは--moe… | 🟢 要実測 | 対象バックエンド: MoE routed expertsのホストRAM/デバイスキャッシュ（GPUオフロード併用時を含む）。具体的なベンチマーク環境・数値は確認したPR冒頭には記載なし。 |
| New [b13754](https://github.com/ggml-org/llama.cpp/releases/tag/b13754) | PR #36068を収録したリリース。CUDAバックエンドのMMVQカーネル設定をMMQと同様のconfigシステムへリファクタリングし、GPUアーキテクチャ・ggml型・バッチサイズごとにテンプレートパラメータを設定可能にした。 | 🔴 対象外 | 対象バックエンド: CUDA（MMVQカーネル）。投稿者のクラスタ環境で性能とコンパイル時間を測定（詳細なGPU型番・数値はPR本文に記載なし）。 |
| New [ggml-quants: floor K-quant super-block scales that would round to zero in fp16](https://github.com/ggml-org/llama.cpp/pull/36127) | 未マージPR（確認時点でopen）。Q4_K・Q5_K・Q6_Kの行量子化器で、極小振幅ブロックのスーパーブロックスケール（Q4_K/Q5_Kはdminも）がfp16で0に丸められる場合に、最小非ゼロfp16サブノーマル（2^-24）へ下限クランプし、全ゼロへの逆量子化を防ぐ修正… | 🔵 要検討 | 投稿者の検証: ref量子化器に対する小規模ラウンドトリップハーネスおよびtest-quantize-fns。ハードウェア詳細はPR本文冒頭に記載なし。 |
| New [b13753](https://github.com/ggml-org/llama.cpp/releases/tag/b13753) | PR #35946を収録したリリース。DistilBERT系列分類モデルの変換・実行時にpre-classifierとclassifierの間でReLUを使うよう修正（Fixes #35941）。pre_classifier.weightを検出した場合にbert.classifi… | 🔵 要検討 | 投稿者の検証環境: Windows CPU。ベースライン525dba5653。F16 GGUFとFP32 Transformers 4.57.6を比較（DistilBERTリビジョン 714eb0fa… |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。

**[詳細レポート](judgments/2026-12-29T103002+0900-fb1175a5/README.md)**

- **b13755：** 未確認 — 第三者による再現の有無（未調査・未確認）。／利用者による実測（未実施）。／トークン当たりの処理速度への影響値（PR冒頭では未確認）。
- **b13758: llama_moe_cache: add disk-backed host cache (#33248)：** 未確認 — 投稿者および第三者による速度・メモリベンチマーク数値（確認したPR冒頭には記載なし）。／利用者による実測（未実施）。
- **b13754：** 未確認 — 投稿者のクラスタの具体的なGPU構成とベンチマーク数値（未確認）。／第三者による再現の有無（未調査・未確認）。
- **ggml-quants: floor K-quant super-block scales that would round to zero in fp16：** 未確認 — imatrix（impl）経路における小振幅ブロックでの実測結果（投稿者も未実施と明記）。／第三者による再現の有無（未調査・未確認）。／マージおよび収録リリースの有無（未マージ）。
- **b13753：** 未確認 — 第三者による再現の有無（未調査・未確認）。／GPUバックエンドや他モデルでの検証結果（未確認）。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
