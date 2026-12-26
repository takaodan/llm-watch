# 検証レポート

[プログラムの説明](https://github.com/takaodan/llm-watch/blob/main/README.md) · [検証履歴](#検証履歴)

<!-- verification-summary:start -->

## 最新の検証

| レポート更新日時（JST） | 出典の最終確認日時（JST） | 最新の検知日時（JST） |
| --- | --- | --- |
| 2026-12-26 17:35:55 | 2026-12-26T17:34:16+09:00 | 2026-12-26T12:00:01+09:00 |

検証完了 5件 ／ 検証不能 0件。

| 要検討 | 要実測 | 保留 | 対象外 |
| :---: | :---: | :---: | :---: |
| 3件 | 2件 | 0件 | 0件 |

\[事実\] llama.cppはSYCL向けに共有マスクの誤読修正とKVキャッシュ処理の改善を公開した。vLLMの重み再読み込みとツール呼び出しの修正、llama.cppのF16プーリング対応は未マージ。\[推論\] 公開済みのSYCL変更は正確性と長文処理性能の両面で要実測、未マージの修正は要検討とする。

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Bugfix\]\[Model Loader\] Reject a layerwise reload that misses a stacked-parameter shard](https://github.com/vllm-project/vllm/pull/77967) | \[事実\] vLLMのレイヤー単位の重み再読み込みで、結合パラメータの構成要素が欠けている場合にValueErrorを送出する修正案。PRは未マージ。 | 🔵 要検討 | \[事実\] 投稿者はmacOSのローカル補助プラグインを使用し、CUDA_VISIBLE_DEVICES=""、VLLM_TARGET_DEVICE=cpu、HF_HUB_OFFLINE=1でpytes… |
| New [b13719](https://github.com/ggml-org/llama.cpp/releases/tag/b13719) | \[事実\] llama.cpp b13719は、SYCLのFlash Attentionで共有マスクを走査する際にsequence % ne33を使う修正を収録。PR #35355はマージ済み。 | 🟢 要実測 | \[事実\] Intel Arc Pro B70（Battlemage BMG-G31）、oneAPI 2026.2、Ubuntu 24.04、kernel 6.17、SYCL0でFLASH_ATTN_E… |
| New [b13718](https://github.com/ggml-org/llama.cpp/releases/tag/b13718) | \[事実\] llama.cpp b13718はSYCLのGGML_OP_FLASH_ATTN_EXTでkv_rows（src\[5\]）に対応。PR #33487はマージ済み。 | 🟢 要実測 | \[事実\] 投稿者はIntel Arc Pro B70、SYCL、Muse-Glimmer-30B Q6_K_L、llama-benchの-fa 1で評価し、mtp-benchではDFlash2を併用。… |
| New [\[Bugfix\]\[Tool Parser\] Support self-closing DeepSeek DSML invoke tags](https://github.com/vllm-project/vllm/pull/77958) | \[事実\] vLLMのDeepSeek向けPython・Rustパーサーで、自己終了形式のDSML invokeタグをストリーミングと非ストリーミングの両方で処理する修正案。PRは未マージ。 | 🔵 要検討 | \[事実\] 投稿者はローカル環境でPythonのpytestとRustのcargo test --locked --offline -p vllm-parser --libを実行。Python側はV3.… |
| New [sycl : support F16 input in POOL_1D and POOL_2D](https://github.com/ggml-org/llama.cpp/pull/35919) | \[事実\] llama.cppのSYCLバックエンドでPOOL_1DとPOOL_2DのF16入力をサポートし、カーネルが読み取れない型をsupports_opで拒否する修正案。PRは未マージ。 | 🔵 要検討 | \[事実\] Intel Arc Pro B70、Level Zero、oneAPI 2026.2、SYCL0でtest-backend-opsを演算別に実行。 |

> [!NOTE]
> 投稿者の測定・第三者による再現・利用者の実測を区別します。「要検討」は、採用の決定や性能の優位性を示すものではありません。

**[詳細レポート](judgments/2026-12-26T173314+0900-4d6e3c14/README.md)**

- **\[Bugfix\]\[Model Loader\] Reject a layerwise reload that misses a stacked-parameter shard：** 未確認 — \[事実\] 収録リリース、GPUでの動作、推論性能、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **b13719：** 未確認 — \[事実\] 他のSYCLデバイスでの正確性、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **b13718：** 未確認 — \[事実\] b13718単体でのempty_slice=1の結果、投稿者と同条件での第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **\[Bugfix\]\[Tool Parser\] Support self-closing DeepSeek DSML invoke tags：** 未確認 — \[事実\] 収録リリース、実モデルを使った推論速度、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **sycl : support F16 input in POOL_1D and POOL_2D：** 未確認 — \[事実\] 収録リリース、実モデルでの動作と速度、メモリ使用量、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。

<!-- verification-summary:end -->

## 検証履歴

| 根拠の確認日（JST） | 対象 | 結果 |
| --- | --- | --- |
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
