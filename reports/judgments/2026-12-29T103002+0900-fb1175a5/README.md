# 検証レポート

**更新：2026-12-29 10:30:55 JST**

[最新の検証](../../README.md)

## New · b13755

**🟢 要実測** · 検証完了

### A. 更新内容と判定

PR #35798（2026-12-28T13:30:15Zマージ）を収録したリリース。PLaMo 2のMamba出力射影（ssm_out）について、F16または量子化重みのときに各トークン入力を平均絶対値（最小1にクランプ）で除算し、演算後に乗算し直すことでNaN発生を防ぐ。F32/BF16重みは従来グラフを維持。

**判定理由：** \[事実\] PLaMo 2の既存GGUF（F16/量子化）でCUDAおよびCPU Q8_0に発生するNaNを解消する修正がリリースb13755に収録されている（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13755)）。\[推論\] 実利用環境でのNaN解消と既存GGUFの挙動確認が必要なため、要実測と判定する。

**評価環境：** 投稿者の検証環境: Intel Xeon Silver 4210、NVIDIA L40S（CUDA）、対象モデル pfnet/plamo-2-1b。比較基準: master (3eb48dc7e)。

### B. 性能報告と再現状況

- \[事実\] 投稿者はpfnet/plamo-2-1bでssm_outの入力が6トークン後に5e5、472トークン後に3e10に達し、半精度の上限65504を超えると報告（[出典](https://github.com/ggml-org/llama.cpp/pull/35798)）。
- \[事実\] 投稿者はF16/量子化ssm_out重みでCUDA上、およびQ8_0でCPU上に発生していたNaNへの修正としてPR #35798を提出し、b13755に収録済み（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13755)）。
- \[事実\] 第三者による性能・動作の再現は確認時点では未確認。

### C. 不具合・制約・注意点

- F32/BF16以外のssm_out重み（F16および量子化版）で既存GGUFを動かす場合の修正であり、コンバータ側の別修正（#36123）や先行修正（#35789）とは別の問題（#35782）を対象とする。
- 入力が全ゼロのトークンは0除算を避けるためスケールを1以上にクランプする実装になっている。

### D. 未確認事項

- 第三者による再現の有無（未調査・未確認）。
- 利用者による実測（未実施）。
- トークン当たりの処理速度への影響値（PR冒頭では未確認）。

### E. 次に確認すること

PLaMo 2の既存F16/量子化GGUFを利用する場合、対象環境（CUDAおよびCPU Q8_0）で長文入力時のNaN解消と出力品質を実測する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13755](https://github.com/ggml-org/llama.cpp/releases/tag/b13755) · 確認 2026-12-29T01:30:15+00:00 — b13755のリリースノートにPR #35798（model : scale the input of ssm_out in plamo2）の収録を確認。
- [https://github.com/ggml-org/llama.cpp/pull/35798](https://github.com/ggml-org/llama.cpp/pull/35798) · 確認 2026-12-29T01:30:20+00:00 — PR #35798が2026-12-28T13:30:15Zにマージ済みであること、対象モデル（pfnet/plamo-2-1b）と評価環境（Intel Xeon Silver 4210、NVIDIA L40S、CUDA）を確認。

## New · b13758: llama_moe_cache: add disk-backed host cache (#33248)

**🟢 要実測** · 検証完了

### A. 更新内容と判定

PR #33248（2026-12-28T14:36:37Zマージ）を収録したリリース。MoEのrouted experts向けに、モデルファイルとデバイスキャッシュの間にホストRAM階層（GGUF -&gt; host tier -&gt; device cache）を追加。サイズは--moe-cache-host-mibまたは--moe-cache-fitで指定し、512 MiB単位のpinnedチャンクで確保する。

**判定理由：** \[事実\] RAMに収まらないMoEモデル向けにdisk-backed host cacheが正式リリースb13758に収録された（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13758)）。\[推論\] 実効スループットとメモリ・I/O挙動の確認が必要なため、要実測と判定する。

**評価環境：** 対象バックエンド: MoE routed expertsのホストRAM/デバイスキャッシュ（GPUオフロード併用時を含む）。具体的なベンチマーク環境・数値は確認したPR冒頭には記載なし。

### B. 性能報告と再現状況

- \[事実\] expertsはmmapのまま維持し、デバイスキャッシュとホストキャッシュ双方のミス時はホストスロットに読み込み後デバイスへアップロードし、両階層ともLRUで退避する（[出典](https://github.com/ggml-org/llama.cpp/pull/33248)）。
- \[事実\] pinnedメモリ確保に失敗した場合はpageableメモリにフォールバックし、それも失敗した場合は確保済みチャンクサイズへ縮小する（[出典](https://github.com/ggml-org/llama.cpp/pull/33248)）。
- \[事実\] expertsがホストキャッシュ後の空きRAMに収まらない場合は既存のdirect I/Oリーダーを使用し、収まる場合はページキャッシュ経由で読み込む（[出典](https://github.com/ggml-org/llama.cpp/pull/33248)）。
- \[事実\] 第三者による再現は確認時点では未確認。

### C. 不具合・制約・注意点

- RAMに収まらないMoEモデルを主対象とする機能であり、ホストキャッシュの読み込み失敗時にabortするコミットがリリースノートに含まれている（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13758)）。
- 大規模なpinnedメモリ確保はシステム制限により失敗し、pageableメモリへフォールバックする可能性がある。

### D. 未確認事項

- 投稿者および第三者による速度・メモリベンチマーク数値（確認したPR冒頭には記載なし）。
- 利用者による実測（未実施）。

### E. 次に確認すること

RAMに収まらない大規模MoEモデルで--moe-cache-host-mibおよび--moe-cache-fitを指定し、速度・メモリ使用量・direct I/Oとpageableフォールバックの挙動を実測する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13758](https://github.com/ggml-org/llama.cpp/releases/tag/b13758) · 確認 2026-12-29T01:30:15+00:00 — b13758のリリースノートにPR #33248（llama_moe_cache: add disk-backed host cache）の収録を確認。
- [https://github.com/ggml-org/llama.cpp/pull/33248](https://github.com/ggml-org/llama.cpp/pull/33248) · 確認 2026-12-29T01:30:21+00:00 — PR #33248が2026-12-28T14:36:37Zにマージ済みであること、階層構造・オプション名・pinnedチャンク確保とdirect I/O判定仕様を確認。

## New · b13754

**🔴 対象外** · 検証完了

### A. 更新内容と判定

PR #36068（2026-12-28T13:13:22Zマージ）を収録したリリース。CUDAバックエンドのMMVQカーネル設定をMMQと同様のconfigシステムへリファクタリングし、GPUアーキテクチャ・ggml型・バッチサイズごとにテンプレートパラメータを設定可能にした。

**判定理由：** \[事実\] PR #36068は挙動変化を意図しないCUDA MMVQカーネル設定のリファクタリングであり、b13754に収録済み（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13754)）。\[推論\] 現時点で利用者側の性能・品質・機能変化が見込まれないため対象外と判定する。

**評価環境：** 対象バックエンド: CUDA（MMVQカーネル）。投稿者のクラスタ環境で性能とコンパイル時間を測定（詳細なGPU型番・数値はPR本文に記載なし）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はmasterからの挙動・性能変化はないはずであり、個別GPU向け最適化PRをマージしやすくするための変更と説明している（[出典](https://github.com/ggml-org/llama.cpp/pull/36068)）。
- \[事実\] 投稿者は新旧コードのパラメータ空間を走査するテストと、自身のクラスタ上での性能・コンパイル時間ベンチマークで確認したと記載している（[出典](https://github.com/ggml-org/llama.cpp/pull/36068)）。
- \[事実\] 第三者による再現は確認時点では未確認。

### C. 不具合・制約・注意点

- 機能追加や性能改善を直接意図した変更ではなく、CUDA内部のリファクタリングにとどまる。

### D. 未確認事項

- 投稿者のクラスタの具体的なGPU構成とベンチマーク数値（未確認）。
- 第三者による再現の有無（未調査・未確認）。

### E. 次に確認すること

このconfigシステムを用いた個別GPU向けMMVQ最適化PRが今後公開された段階で再評価する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13754](https://github.com/ggml-org/llama.cpp/releases/tag/b13754) · 確認 2026-12-29T01:30:15+00:00 — b13754のリリースノートにPR #36068（CUDA: refactor MMVQ kernel configuration）の収録を確認。
- [https://github.com/ggml-org/llama.cpp/pull/36068](https://github.com/ggml-org/llama.cpp/pull/36068) · 確認 2026-12-29T01:30:21+00:00 — PR #36068が2026-12-28T13:13:22Zにマージ済みであること、挙動変化を意図しないリファクタリングであることを確認。

## New · ggml-quants: floor K-quant super-block scales that would round to zero in fp16

**🔵 要検討** · 検証完了

### A. 更新内容と判定

未マージPR（確認時点でopen）。Q4_K・Q5_K・Q6_Kの行量子化器で、極小振幅ブロックのスーパーブロックスケール（Q4_K/Q5_Kはdminも）がfp16で0に丸められる場合に、最小非ゼロfp16サブノーマル（2^-24）へ下限クランプし、全ゼロへの逆量子化を防ぐ修正（Fixes #36124）。

**判定理由：** \[事実\] K-quant（Q4_K/Q5_K/Q6_K）で極小振幅ブロックが全ゼロに劣化する不具合への修正PRが提出されており、通常振幅ではバイト同一と報告されている（[出典](https://github.com/ggml-org/llama.cpp/pull/36127)）。\[推論\] 量子化精度の不具合修正として価値があるが未マージのため、要検討と判定する。

**評価環境：** 投稿者の検証: ref量子化器に対する小規模ラウンドトリップハーネスおよびtest-quantize-fns。ハードウェア詳細はPR本文冒頭に記載なし。

### B. 性能報告と再現状況

- \[事実\] 投稿者のref量子化器ラウンドトリップ検証では、Q6_Kの振幅1e-4/1e-5が修正前のd=0（0/256非ゼロ、RMS誤差100%）からd=5.96e-08（254/256非ゼロ、1e-4で1.23%、1e-5で3.35%）に改善したと報告（[出典](https://github.com/ggml-org/llama.cpp/pull/36127)）。
- \[事実\] 投稿者の検証では、Q4_K/Q5_Kの振幅1e-5が修正前のd=0（RMS誤差約187%）から8.26%および3.84%に改善し、通常振幅1e-3では3型ともバイト同一、test-quantize-fnsを通過したと報告（[出典](https://github.com/ggml-org/llama.cpp/pull/36127)）。
- \[事実\] 第三者による再現は確認時点では未確認。

### C. 不具合・制約・注意点

- 確認時点（2026-12-29T01:30:22+00:00）で未マージ（open）であり、リリース未収録。
- 投稿者自身が制約として、imatrix（impl）経路の個別の小振幅テストは未実施であると明記している。

### D. 未確認事項

- imatrix（impl）経路における小振幅ブロックでの実測結果（投稿者も未実施と明記）。
- 第三者による再現の有無（未調査・未確認）。
- マージおよび収録リリースの有無（未マージ）。

### E. 次に確認すること

PR #36127のレビュー状況・マージ有無、およびimatrix（impl）経路での小振幅検証結果を追跡する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/36127](https://github.com/ggml-org/llama.cpp/pull/36127) · 確認 2026-12-29T01:30:22+00:00 — PR #36127がopen（未マージ）であること、Fixes #36124、Q4_K/Q5_K/Q6_Kの修正内容と投稿者のRMS誤差測定結果、imatrix経路の制約を確認。

## New · b13753

**🔵 要検討** · 検証完了

### A. 更新内容と判定

PR #35946（2026-12-28T13:03:45Zマージ）を収録したリリース。DistilBERT系列分類モデルの変換・実行時にpre-classifierとclassifierの間でReLUを使うよう修正（Fixes #35941）。pre_classifier.weightを検出した場合にbert.classifier.activationを記録する。

**判定理由：** \[事実\] DistilBERT分類モデルでtanhフォールバックにより出力順位が変わっていた不具合（#35941）の修正がb13753に収録された（[出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13753)）。\[推論\] 対象モデルを利用する場合に再変換を要する重要な精度修正のため、要検討と判定する。

**評価環境：** 投稿者の検証環境: Windows CPU。ベースライン525dba5653。F16 GGUFとFP32 Transformers 4.57.6を比較（DistilBERTリビジョン 714eb0fa89d2f80546fda750413ed43d93601a13、TinyBERTリビジョン 81d1926f67cb8eee2c2be17ca9f793c7c3bd20cc）。

### B. 性能報告と再現状況

- \[事実\] 投稿者はWindows CPU環境でFP32 Transformers 4.57.6とF16 GGUFを比較し、distilbert/distilbert-base-uncased-finetuned-sst-2-englishの最大絶対logit差が1.379034から0.003864に低下し、先頭logitの順位がTransformersと一致したと報告（[出典](https://github.com/ggml-org/llama.cpp/pull/35946)）。
- \[事実\] 投稿者はcross-encoder/ms-marco-TinyBERT-L-2-v2のスコア変化が従来から0.00001以内であったと報告（[出典](https://github.com/ggml-org/llama.cpp/pull/35946)）。
- \[事実\] 第三者による再現は確認時点では未確認。

### C. 不具合・制約・注意点

- 既存のGGUFファイル（bert.classifier.activation未記録）は引き続きtanhを使用するため、修正を反映するには元重みからの再変換が必要。

### D. 未確認事項

- 第三者による再現の有無（未調査・未確認）。
- GPUバックエンドや他モデルでの検証結果（未確認）。

### E. 次に確認すること

DistilBERT系の分類モデルを利用している場合は、元重みからGGUFを再変換してTransformers出力との一致を確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13753](https://github.com/ggml-org/llama.cpp/releases/tag/b13753) · 確認 2026-12-29T01:30:16+00:00 — b13753のリリースノートにPR #35946（convert : use ReLU for DistilBERT classification）の収録を確認。
- [https://github.com/ggml-org/llama.cpp/pull/35946](https://github.com/ggml-org/llama.cpp/pull/35946) · 確認 2026-12-29T01:30:22+00:00 — PR #35946が2026-12-28T13:03:45Zにマージ済みであること、Windows CPUでの検証環境、logit差（1.379034 -&gt; 0.003864）、既存GGUFは再変換が必要であることを確認。

## 検証データと実行記録

[入力データ](input.json) · [取得したメタデータ](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果（JSON）](result.json) · [実行記録](manifest.json)
