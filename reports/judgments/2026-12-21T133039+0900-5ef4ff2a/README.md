# 検証レポート

**更新：2026-12-21 13:31:17 JST**

[最新の検証](../../README.md)

## 🆕 NEW · \[Model\] Enable EPLB for Mistral 5 with MTP

**🔵 要検討** · 検証完了

### A. 更新内容と判定

Mistral 5 (Mistral5ForCausalLM) で --enable-eplb と MTP (Multi-Token Prediction) 投機的デコーディングの併用を有効化する修正 (open PR #76062)。

**判定理由：** \[事実\] Mistral 5におけるEPLBとMTPの併用時の配線漏れ・設定継承不具合を修正するPRであり、単一GPUでの動作報告がある ([出典](https://github.com/vllm-project/vllm/pull/76062))。\[推論\] ただし未マージかつマルチランク分散環境が未検証であるため、マージ後に継続確認する価値がある。

**評価環境：** GPU: single NVIDIA GB300 (SM103)、バックエンド: MARLIN (target MoE) / FlashInfer CuTe-DSL (MTP draft)、モデル: mistralai/NemoChonk-Nano-95B-A7B-Preview

### B. 性能報告と再現状況

- \[投稿者の主張\] 単一GB300 (SM103) 上での単体テスト tests/models/mistral/test_mistral5.py が 48 passed, 0 skipped (43.19s) で通過 ([出典](https://github.com/vllm-project/vllm/pull/76062))
- \[投稿者の主張\] 単一GB300診断サーブ (mistralai/NemoChonk-Nano-95B-A7B-Preview, --enable-eplb, num_redundant_experts=4 + MTP3) で 7/7 応答成功、10回のEPLB再配置完了、48.59% MTP3 acceptance (207/426 tokens) ([出典](https://github.com/vllm-project/vllm/pull/76062))

### C. 負の情報

- PRはopen (未マージ)。
- マルチランク分散環境 (TP &gt; 1 / DP &gt; 1) でのクロスランクexpert転送は未検証。単一GPU検証には parallel.py のローカル診断用オーバーライドを使用。

### D. 未確認事項

- 第三者による独立再現の有無は未確認。
- マルチランク分散環境 (TP &gt; 1 / DP &gt; 1) での実測性能は未確認。

### E. 次の確認

PRのマージ状況と、マルチランク分散環境 (TP &gt; 1 / DP &gt; 1) での検証結果の追記を確認する。

### 出典

- [https://github.com/vllm-project/vllm/pull/76062](https://github.com/vllm-project/vllm/pull/76062) · 確認 2026-12-21T13:31:00+09:00 — PR #76062がopen状態であること、MistralLatentMoE/Mistral5ForCausalLM/Mistral5MTPの修正内容、単一GB300でのテスト・診断サーブ結果を確認。

## 🆕 NEW · llama : support recurrent state cache quantization (-cts) for Nemotron-H / Nemotron-H-MoE

**🟢 要実測** · 検証完了

### A. 更新内容と判定

Nemotron-H / Nemotron-H-MoE (Mamba-2ハイブリッド) 向けに再帰状態キャッシュ量子化 (-cts f16 / q8_0) をサポートする修正 (open PR #35344)。

**判定理由：** \[事実\] Mamba-2ハイブリッドモデルでの状態キャッシュ量子化により、PPLを維持したまま状態メモリを最大3.77倍削減し同時スロット数を増やせると報告されている ([出典](https://github.com/ggml-org/llama.cpp/pull/35344))。\[推論\] メモリ制約環境や多並列サービングでの有用性が高く、マージ後の実測確認が推奨される。

**評価環境：** GPU: RTX 5090 32GB (sm_120, CUDA 12.8)、設定: -ngl 99、モデル: Nemotron-Labs-Cascade-3-30B-A3B Q4_K_M / Muse Glimmer 1.5

### B. 性能報告と再現状況

- \[投稿者の主張\] RTX 5090 32GB (CUDA 12.8, -ngl 99) で Nemotron-Labs-Cascade-3-30B-A3B Q4_K_M を実行し、状態メモリが f32 46.00 MiB -&gt; f16 23.00 MiB (2.0x) -&gt; q8_0 12.22 MiB (3.77x) に削減 ([出典](https://github.com/ggml-org/llama.cpp/pull/35344))
- \[投稿者の主張\] wiki2 PPL (48x512) は f32/f16/q8_0 すべて 8.8602 +/- 0.2119 で同一、gen t/s (-n 256, llama-cli) は f32 333.0 / f16 315.6 (-5.2%) / q8_0 301.2 (-9.5%) ([出典](https://github.com/ggml-org/llama.cpp/pull/35344))
- \[投稿者の主張\] llama-server (4096 ctx/slot) の最大同時スロット数が f32 の 96スロット (-np 128でOOM) から q8_0 で 160スロット (-np 192でOOM) に増加 ([出典](https://github.com/ggml-org/llama.cpp/pull/35344))

### C. 負の情報

- PRはopen (未マージ)。
- 生成速度は f16 で -5.2%、q8_0 で -9.5% 低下する。量子化状態では greedy decoding 時に高エントロピー位置でトークン分岐が生じる。llama-bench は -cts 未対応。

### D. 未確認事項

- 第三者による独立再現の有無は未確認。
- CPUバックエンドでの -cts 実行時の性能変化は未確認。

### E. 次の確認

PRのマージ後、Nemotron-H系モデルで -cts f16 / q8_0 を用いたメモリ削減量と生成速度低下のトレードオフを実測する。

### 出典

- [https://github.com/ggml-org/llama.cpp/pull/35344](https://github.com/ggml-org/llama.cpp/pull/35344) · 確認 2026-12-21T13:31:00+09:00 — PR #35344がopen状態であること、build_mamba2_layer::get_ssm_rowsでのF32キャスト修正、RTX 5090でのベンチマーク結果を確認。

## 🆕 NEW · b13549

**🔵 要検討** · 検証完了

### A. 更新内容と判定

llama.cpp リリース b13549: GPT-NeoXのデフォルト活性化関数をGELU_ERFに変更し、hidden activationメタデータの保存・読み込みに対応 (#33441)。

**判定理由：** \[事実\] 2026-12-20T17:21:14Z公開の公式リリースで、GPT-NeoXのデフォルト活性化関数変更とメタデータ対応が含まれる ([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13549))。\[推論\] モデル互換性に関わる仕様変更のため、該当モデル利用時に確認が必要。

**評価環境：** llama.cpp リリース b13549 (CPU/GPU各プラットフォーム向けバイナリ提供)

### B. 性能報告と再現状況

- \[公式リリース\] GPT-NeoXのデフォルトをGELU_ERFとし、hidden activationメタデータの保存・読み込みと警告を追加 (#33441) ([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13549))

### C. 負の情報

- 該当なし (リリースノート上に不具合・回帰の記載なし)

### D. 未確認事項

- 推論性能や精度への具体的な数値影響はリリースノートに記載がなく未確認。

### E. 次の確認

GPT-NeoX系モデルを扱う場合、GGUF変換・読み込み時のhidden activationメタデータ挙動を確認する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13549](https://github.com/ggml-org/llama.cpp/releases/tag/b13549) · 確認 2026-12-21T13:31:00+09:00 — リリース b13549 の公開日時 (2026-12-20T17:21:14Z) と変更内容 (#33441) を確認。

## 🆕 NEW · b13550

**🔵 要検討** · 検証完了

### A. 更新内容と判定

llama.cpp リリース b13550: ggml-cuda の MMVQ カーネル起動の簡素化 (#35142)。

**判定理由：** \[事実\] 2026-12-20T18:16:26Z公開の公式リリースで、ggml-cudaのMMVQカーネル起動処理の整理が行われた ([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13550))。\[推論\] CUDAバックエンドの保守性・起動効率に関わる変更であり、対象環境での確認価値がある。

**評価環境：** llama.cpp リリース b13550 (CUDAバックエンド)

### B. 性能報告と再現状況

- \[公式リリース\] grid/block次元の計算を1回にまとめ、単一launch siteからカーネル引数を渡すよう変更。multi-token MoEパスとfusionチェックを共有し、small-KおよびGB10特殊化は維持 (#35142) ([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13550))

### C. 負の情報

- 該当なし (リリースノート上に不具合・回帰の記載なし)

### D. 未確認事項

- カーネル起動簡素化による具体的な速度変化はリリースノートに記載がなく未確認。

### E. 次の確認

CUDA環境でのMMVQおよびmulti-token MoEパスの動作に回帰がないか注視する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13550](https://github.com/ggml-org/llama.cpp/releases/tag/b13550) · 確認 2026-12-21T13:31:00+09:00 — リリース b13550 の公開日時 (2026-12-20T18:16:26Z) と変更内容 (#35142) を確認。

## 🆕 NEW · b13551

**🟢 要実測** · 検証完了

### A. 更新内容と判定

llama.cpp リリース b13551: CUDA MMQ MMAパス向けにロード時に IQ2_S を Q8_0 へ再量子化する機能を追加 (#35307)。

**判定理由：** \[事実\] 2026-12-20T19:56:37Z公開の公式リリースで、CUDA MMQ MMAパスにおける IQ2_S の Q8_0 再量子化対応が追加された ([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13551))。\[推論\] 低ビット量子化 (IQ2_S) のCUDA実行性能やVRAM消費に影響する可能性があるため、実測での確認が有用。

**評価環境：** llama.cpp リリース b13551 (CUDAバックエンド、MMQ MMAパス)

### B. 性能報告と再現状況

- \[公式リリース\] CUDA MMQ MMAパス向けに、モデルロード時に IQ2_S を Q8_0 へ再量子化 (c=2 exact max sub-block) する処理を追加 (#35307) ([出典](https://github.com/ggml-org/llama.cpp/releases/tag/b13551))

### C. 負の情報

- 該当なし (リリースノート上に不具合・回帰の記載なし)

### D. 未確認事項

- IQ2_S の Q8_0 再量子化による具体的な速度向上幅やVRAM増加量はリリースノートに記載がなく未確認。

### E. 次の確認

CUDA環境で IQ2_S 量子化モデルを使用する際のロード時間、VRAM使用量、推論速度を実測する。

### 出典

- [https://github.com/ggml-org/llama.cpp/releases/tag/b13551](https://github.com/ggml-org/llama.cpp/releases/tag/b13551) · 確認 2026-12-21T13:31:00+09:00 — リリース b13551 の公開日時 (2026-12-20T19:56:37Z) と変更内容 (#35307) を確認。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
