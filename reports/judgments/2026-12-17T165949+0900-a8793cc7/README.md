# 検証レポート

**更新：2026-12-17 17:00:42 JST**

[最新の検証](../../README.md)

## 🆕 NEW · Smaller, Cheaper, Faster: Small Language Models Are Competent Chest CT Report Generators

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://arxiv.org/abs/2612.25678v1), 2026-12-17) 0.1B〜0.6Bの小規模LMがcross-attention経由で3D CTエンコーダ（SPECTRE等）を読み込み、SFTとGRPO（RL）で胸部CTレポートを生成する手法の論文が公開された。

**判定理由：** \[事実\]([出典](https://arxiv.org/abs/2612.25678v1), 2026-12-17) 小規模LM（0.1B〜0.6B）による医療用3D CTレポート生成の効率化が報告されている。\[推論\] ただしアブストラクト上では重み・コードの公開URLやライセンスが確認できず、現時点では具体的な検証・実測に進めないため保留とする。

**評価環境：** \[事実\]([出典](https://arxiv.org/abs/2612.25678v1), 2026-12-17) 3D CTエンコーダ（SPECTRE等）＋0.1B〜0.6B LM、評価指標はRadMatch（sER）およびCRG。詳細なハードウェア環境はアブストラクト上では未記載。

### B. 性能報告と再現状況

- \[投稿者主張\]([出典](https://arxiv.org/abs/2612.25678v1)) 0.1B〜0.6Bの4つのLMで、RadMatchのsignificant-error rate (sER) において4.2BのNV-Reason-CTと同等、CRGではすべて上回り、学習GPU時間は4〜8%、推論速度は2〜12倍高速と報告。
- \[独立再現\] 一次ソース上で第三者による独立再現は未確認。

### C. 負の情報

- 該当なし

### D. 未確認事項

- 重みの公開有無とURL、コード公開URL、ライセンスおよび商用利用可否、評価ハードウェア詳細、量子化版の有無、主要ランタイム対応状況、第三者再現の有無。

### E. 次の確認

論文PDFおよび関連リポジトリで重み・コードの公開有無とライセンス、詳細な評価環境を確認する。

### 出典

- [https://arxiv.org/abs/2612.25678v1](https://arxiv.org/abs/2612.25678v1) · 確認 2026-12-17T17:00:00+09:00 — タイトル、著者、公開日(2026/12/16)、および0.1B〜0.6B LMによる胸部CTレポート生成の主張（RadMatch sER同等、CRG向上、学習GPU時間4〜8%、推論2〜12倍高速）を確認。

## 🆕 NEW · allenai/molmoweb2_2B

**🔵 要検討** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B/raw/main/README.md), 2026-12-17) Ai2によるQwen3.5-2BベースのマルチモーダルWebエージェント最終RLモデル（総パラメータ数2,213,241,664）が公開された。

**判定理由：** \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B/raw/main/README.md), 2026-12-17) 2Bクラス（VRAM 8〜16GB）でvLLM 0.19.1およびSGLangで直接サービング可能なマルチモーダルWebエージェントであり、ベンチマーク結果が明記されている。\[推論\] 小型モデルでのエージェント用途として追加検討の価値があるため要検討とする。

**評価環境：** \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B/raw/main/README.md), 2026-12-17) vLLM 0.19.1（1× H100でテスト）、SGLang、transformers対応。温度0.7、top-p 0.8、1280x720ビューポート、100ステップ上限で評価。推奨VRAM 8〜16GB（ダウンロードサイズ4.4GB）。

### B. 性能報告と再現状況

- \[投稿者主張\]([出典](https://huggingface.co/allenai/molmoweb2_2B/raw/main/README.md)) WebVoyagerで68.4%、Online-Mind2Web (GPT-6 Luna)で45.1%、DeepShopで40.9%、WebTailBench2でprocess 30.7% / outcome 16.8%、Odysseysでrubric avg 21.9% / perfect 6.5%と報告。WebTailBench-Refusalsの拒否率は93.4%。
- \[独立再現\] 一次ソース上で第三者による独立再現は未確認。

### C. 負の情報

- \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B/raw/main/README.md), 2026-12-17) すべての有害リクエストを拒否できるわけではなく（WebTailBench-Refusals拒否率93.4%）、安全なサンドボックス環境での実行が推奨されている。
- \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B/raw/main/LICENSE), 2026-12-17) リポジトリ内にLICENSE原文ファイルが存在しない（Entry not found）。

### D. 未確認事項

- LICENSE原文ファイル未配置のため原文に基づく商用利用可否の最終確認、同リポジトリ外の量子化版（GGUF等）の網羅的確認、第三者による独立再現の有無。

### E. 次の確認

vLLM等での実機動作およびWebエージェントタスクでの実測検証、ならびにApache-2.0ライセンス原文の適用確認を検討する。

### 出典

- [https://huggingface.co/allenai/molmoweb2_2B/raw/main/README.md](https://huggingface.co/allenai/molmoweb2_2B/raw/main/README.md) · 確認 2026-12-17T17:00:00+09:00 — Qwen3.5-2Bベース、vLLM 0.19.1/SGLang対応、WebVoyager 68.4%等の評価値、VRAM 8-16GB要件、apache-2.0フロントマターを確認。
- [https://huggingface.co/allenai/molmoweb2_2B/raw/main/LICENSE](https://huggingface.co/allenai/molmoweb2_2B/raw/main/LICENSE) · 確認 2026-12-17T17:00:00+09:00 — LICENSEファイルがリポジトリ内に未配置（Entry not found）であることを確認。

## 🆕 NEW · allenai/molmoweb2_2B_stage1

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage1/raw/main/README.md), 2026-12-17) MolmoWeb2-2BのStage 1 SFT中間チェックポイント（26,000ステップ）が研究・再現性目的で公開された。

**判定理由：** \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage1/raw/main/README.md), 2026-12-17) 本リポジトリはStage 2 SFTの開始点となる中間チェックポイントであり、エージェント利用には最終RL版が推奨されている。\[推論\] 実用・検証対象としては最終RL版を優先すべきため保留とする。

**評価環境：** \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage1/raw/main/README.md), 2026-12-17) Qwen/Qwen3.5-2Bベース、library_name: transformers。

### B. 性能報告と再現状況

- \[投稿者主張\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage1/raw/main/README.md)) WebTailBench-Refusalsでの拒否率は6.3%と報告。エージェントとしての利用には最終RL版（allenai/molmoweb2_2B）の使用が案内されている。
- \[独立再現\] 一次ソース上で第三者による独立再現は未確認。

### C. 負の情報

- \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage1/raw/main/README.md), 2026-12-17) Stage 2 SFTおよびRL未適用の中間チェックポイントであり、安全性拒否率が6.3%と低い。

### D. 未確認事項

- LICENSE原文に基づく商用利用可否（READMEフロントマターのみ）、GGUF等の量子化版有無、第三者再現の有無。

### E. 次の確認

最終RL版（allenai/molmoweb2_2B）を優先して検証し、本チェックポイントは学習再現が必要な場合のみ参照する。

### 出典

- [https://huggingface.co/allenai/molmoweb2_2B_stage1/raw/main/README.md](https://huggingface.co/allenai/molmoweb2_2B_stage1/raw/main/README.md) · 確認 2026-12-17T17:00:00+09:00 — Stage 1 SFT中間チェックポイントであること、最終RL版（allenai/molmoweb2_2B）の利用推奨、apache-2.0フロントマターを確認。

## 🆕 NEW · allenai/molmoweb2_2B_stage2

**🟡 保留** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage2/raw/main/README.md), 2026-12-17) MolmoWeb2-2BのStage 2 SFT中間チェックポイント（1エポック・3,521ステップ）が研究・再現性目的で公開された。

**判定理由：** \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage2/raw/main/README.md), 2026-12-17) 本リポジトリはRLの開始点となる中間チェックポイントであり、エージェント利用には最終RL版が推奨されている。\[推論\] 実用・検証対象としては最終RL版を優先すべきため保留とする。

**評価環境：** \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage2/raw/main/README.md), 2026-12-17) Qwen/Qwen3.5-2Bベース、library_name: transformers。

### B. 性能報告と再現状況

- \[投稿者主張\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage2/raw/main/README.md)) WebTailBench-Refusalsでの拒否率は96.7%と報告。エージェントとしての利用には最終RL版（allenai/molmoweb2_2B）の使用が案内されている。
- \[独立再現\] 一次ソース上で第三者による独立再現は未確認。

### C. 負の情報

- \[事実\]([出典](https://huggingface.co/allenai/molmoweb2_2B_stage2/raw/main/README.md), 2026-12-17) RL未適用の中間チェックポイントである。

### D. 未確認事項

- LICENSE原文に基づく商用利用可否（READMEフロントマターのみ）、GGUF等の量子化版有無、第三者再現の有無。

### E. 次の確認

最終RL版（allenai/molmoweb2_2B）を優先して検証し、本チェックポイントは学習再現が必要な場合のみ参照する。

### 出典

- [https://huggingface.co/allenai/molmoweb2_2B_stage2/raw/main/README.md](https://huggingface.co/allenai/molmoweb2_2B_stage2/raw/main/README.md) · 確認 2026-12-17T17:00:00+09:00 — Stage 2 SFT中間チェックポイントであること、最終RL版（allenai/molmoweb2_2B）の利用推奨、apache-2.0フロントマターを確認。

## 🆕 NEW · allenai/SamudrACE2-CM4

**🔴 対象外** · 検証完了

### A. 更新内容と判定

\[事実\]([出典](https://huggingface.co/allenai/SamudrACE2-CM4/raw/main/README.md), 2026-12-17) 大気・海洋・海氷の結合気候モデルエミュレータSamudrACE2-CM4が公開された。

**判定理由：** \[事実\]([出典](https://huggingface.co/allenai/SamudrACE2-CM4/raw/main/README.md), 2026-12-17) 本モデルは気候シミュレーション用エミュレータ（fmeライブラリ）であり、LLMや音声等の推論モデル・ランタイムではない。\[推論\] 監視対象範囲外であるため対象外とする。

**評価環境：** \[事実\]([出典](https://huggingface.co/allenai/SamudrACE2-CM4/raw/main/README.md), 2026-12-17) fme&gt;=2026.12.0、単一GPU推論。

### B. 性能報告と再現状況

- \[投稿者主張\]([出典](https://huggingface.co/allenai/SamudrACE2-CM4/raw/main/README.md)) GFDL CM4.0を1度グリッドでエミュレートする研究用気候モデル（fme&gt;=2026.12.0が必要）。
- \[独立再現\] 該当なし（対象範囲外のため未調査）。

### C. 負の情報

- \[事実\]([出典](https://huggingface.co/allenai/SamudrACE2-CM4/raw/main/README.md), 2026-12-17) 現業の気候予測には使用不可の研究用ツールである旨の免責事項あり。

### D. 未確認事項

- 該当なし

### E. 次の確認

対象範囲外のため対応不要。

### 出典

- [https://huggingface.co/allenai/SamudrACE2-CM4/raw/main/README.md](https://huggingface.co/allenai/SamudrACE2-CM4/raw/main/README.md) · 確認 2026-12-17T17:00:00+09:00 — 結合大気・海洋・海氷気候エミュレータでありfme&gt;=2026.12.0を要することを確認。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
