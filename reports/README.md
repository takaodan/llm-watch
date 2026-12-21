# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-21 14:55:59 | 2026-12-21T14:55:10+09:00 | 2026-12-21T12:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 3件 | 2件 | 0件 | 0件 |

ggml-org/llama.cpp のプレリリース5件（b13552、b13554、b13555、b13556、b13557）を一次ソース（GitHub Releases API および PR API）で確認した。いずれも Snapdragon / Hexagon / OpenCL (Adreno) 関連の変更で、b13554（add+rms_norm融合）と b13557（GDNチャンク化prefill・recurrent cache融合・mamba2 ssm_scan row fold）は要実測、b13552（Hexagon toolchain manifest）、b13555（Adreno 850未解析コンパイラバージョンのE17扱い修正）、b13556（Q4_0 bin-kernel重み復元の32-bit transpose修正）は要検討と判定した。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [b13552](https://github.com/ggml-org/llama.cpp/releases/tag/b13552) | \[事実\] PR #34965「hexagon: utilize a ggml toolchain manifest」を収録した ggml-org/llama.cpp プレリリース（b13552、2026-12-20T20:14:44Z公開）。Hexagon SDKおよびAndro… | 🔵 要検討 | Android release build/install、共有manifestチェック、HTP ADD correctness 31/31 filtered cases against CPU（PR… |
| New [b13554](https://github.com/ggml-org/llama.cpp/releases/tag/b13554) | \[事実\] PR #30184「opencl: fuse the residual add into the following rms_norm * w」を収録した ggml-org/llama.cpp プレリリース（b13554、2026-12-20T20:33:01Z公開）。… | 🟢 要実測 | Adreno 840（llama-bench -fa 1 -p 0 -n 128 -r 2、tg t/s、master a96a04da02 比較、3 interleaved rounds min/m… |
| New [b13555](https://github.com/ggml-org/llama.cpp/releases/tag/b13555) | \[事実\] PR #30555「opencl: treat Adreno 850 with an unparsed compiler version as E17」を収録した ggml-org/llama.cpp プレリリース（b13555、2026-12-20T20:51:28Z… | 🔵 要検討 | OpenCLバックエンド、新しいAdreno 850ドライバ（OpenCL 3.0 QUALCOMM build: 900.0 Compiler 7327125/3）。 |
| New [b13556](https://github.com/ggml-org/llama.cpp/releases/tag/b13556) | \[事実\] PR #35298「opencl : use 32-bit transpose when restoring Q4_0 bin-kernel weights」を収録した ggml-org/llama.cpp プレリリース（b13556、2026-12-20T21:11:… | 🔵 要検討 | OpenCL (Adreno) バックエンド、test-backend-ops の MUL_MAT 2ケース（master 80d05b1e6 と比較）。 |
| New [b13557](https://github.com/ggml-org/llama.cpp/releases/tag/b13557) | \[事実\] PR #30183「opencl: gated delta net chunked prefill and recurrent-cache fusions, mamba2 ssm_scan row fold」を収録した ggml-org/llama.cpp プレリリース… | 🟢 要実測 | OpenCLバックエンド（チャンク化prefillのデフォルト有効対象は X2-90 および Adreno 850 を除く A8x）。 |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-21T145444+0900-c3d3700e/README.md)**

- **b13552：** 未確認 — 推論性能（tok/s、メモリ使用量）への影響は未記載。／Native Windows検証の最新完了状況の詳細。／独立再現の有無は未確認。
- **b13554：** 未確認 — Adreno X2-90のtg128比較結果の完全な数値（取得範囲で一部省略）。／出力品質・精度検証の数値。／独立再現の有無は未確認。
- **b13555：** 未確認 — 修正後の実機テスト結果および性能数値はPR本文に未記載。／独立再現の有無は未確認。
- **b13556：** 未確認 — 取得範囲外の詳細テストログおよび対象Adreno世代の全範囲。／独立再現の有無は未確認。
- **b13557：** 未確認 — 取得したPR本文の先頭範囲にはベンチマーク数値が含まれておらず、性能改善幅・精度検証結果は未確認。／独立再現の有無は未確認。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
