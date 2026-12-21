# 検証レポート

[最新の自動検証結果と履歴](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md) · [プログラムの説明](../README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| 表示更新（JST） | 根拠確認（JST） | 入力の検知（JST） |
| --- | --- | --- |
| 2026-12-16 18:22:36 | 2026-12-16T18:21:19+09:00 | 2026-12-06T10:01:39+09:00 |

検証完了 3件 ／ 検証不能 0件。検証不能の候補は次回再試行します。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 0件 | 2件 | 0件 | 1件 |

3候補すべてを一次ソースから検証した。microsoft/Sico-GUI-2B（2.21B・MIT/ベースApache 2.0のAndroid向けGUIエージェント）とallenai/Molmo3-4B（4.88B・Apache 2.0だが非商用学習データ混在の注意書きあり、2D/3Dグラウンディング統合VLM）はいずれも公式ベンチマークの独立再現や量子化時タスク精度・実測速度が未確認であるため要実測とした。特にMolmo3-4BはTransformersの未マージ不具合修正、vLLM本体のgrounding非対応、llama.cpp本家未対応、Q4量子化時のpointing劣化報告に留意が必要である。allenai/vernierはテキストを扱わない129M/142Mの気象ダウンスケーリング専用モデルであるため対象外とした。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| 🆕 NEW [microsoft/Sico-GUI-2B](https://huggingface.co/microsoft/Sico-GUI-2B) | \[事実\] Microsoft Sico プロジェクトによる Android 向けマルチモーダル GUI エージェントモデル microsoft/Sico-GUI-2B が 2026-12-04 に重み公開（model.safetensors, BF16, gated=false,… | 🟢 要実測 | \[事実\] 学習環境: 8 x NVIDIA H20、7ラウンド合計3.2日。公式推論・評価環境: Python 3.10+、2B BF16 格納可能な GPU、vLLM 0.24.0、Transfor… |
| 🆕 NEW [allenai/vernier](https://huggingface.co/allenai/vernier) | \[事実\] Allen Institute for AI（Ai2）による高解像度気象ダウンスケーリングモデル allenai/vernier が重み公開（PyTorch .pt 形式6チェックポイント、gated=false,  ,  , 2026-12-16）。NOAA の 3 … | 🔴 対象外 | \[事実\] 学習環境: NVIDIA H100 80GB（8基/run）および NVIDIA B200（4基/run）、6チェックポイント計約 610 H100 GPU 時間、学習データ 525 GB。… |
| 🆕 NEW [allenai/Molmo3-4B](https://huggingface.co/allenai/Molmo3-4B) | \[事実\] Allen Institute for AI（Ai2）による空間・3D 理解および 2D/3D グラウンディング特化型マルチモーダル VLM allenai/Molmo3-4B が重み公開（F32 safetensors 4分割、約 20 GB、gated=false,… | 🟢 要実測 | \[事実\] 学習環境: NVIDIA B300 約 4,000 GPU 時間（ステージあたり 32–64 GPU、約3日）。公式推論要件: 推奨 GPU 16 GB 以上（fp32 重みディスク約 20… |

> [!NOTE]
> 投稿者の測定・独立再現・利用者の実測を区別します。要検討は採用や性能優位の確定ではありません。

**[詳細レポート](judgments/2026-12-16T181730+0900-bbdd5775/README.md)**

- **microsoft/Sico-GUI-2B：** 未確認 — \[事実\] AndroidWorld（116タスク）における独立した第三者による再現結果は未確認。／\[事実\] 公式 Model Card および公開一次ソース上で、推論スループット（tok/s）、1ステップあたりレイテンシ、実測 VRAM 使用量は未確認。／\[事実\] コミュニティ GGUF（Xylolabs 等）や ML…
- **allenai/vernier：** 未確認 — \[事実\] 独立した第三者による気象予測精度の再現検証は未確認。／\[事実\] 量子化版（GGUF 等）の存在は未確認。／\[事実\] 根拠URL再照合による撤回事項は該当なし。
- **allenai/Molmo3-4B：** 未確認 — \[事実\] 公式 Model Card に記載された 3D 理解・グラウンディング・ロボット操作ベンチマーク値に対する独立した第三者再現は未確認。／\[事実\] 学習に用いられた「学術・非商用研究限定」サードパーティデータセットの具体範囲が商用利用の法的可否に与える影響は、技術レポートおよび個別データセット規約の精査が未了の…

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
| 2026-12-16 18:17 JST | 3件 | [検証レポート](judgments/2026-12-16T181730+0900-bbdd5775/README.md) |
| 2026-12-06 12:31 JST | 20件 | [検証レポート](judgments/2026-12-06T123143+0900-103c631d/README.md) |
| 2026-12-06 12:22 JST | 20件 | [検証レポート](judgments/2026-12-06T122252+0900-e0a066f4/README.md) |
| 2026-12-03 15:29 JST | 17件 | [検証レポート](judgments/2026-12-03T152925+0900-64434d1a/README.md) |
| 2026-12-03 15:26 JST | 2件 | [検証レポート](judgments/2026-12-03T152634+0900-1f24ad62/README.md) |
| 2026-12-03 | llama.cppのリリース2件 | [要検討2件](judgments/2026-12-03-manual-01/README.md) |
