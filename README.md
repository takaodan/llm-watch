# LLM Watch

LLM Watchは、LLMと推論ランタイムの更新を追い、追加調査や実機評価の価値がある候補を日次レポートにまとめます。

- **収集対象**　GitHubでは llama.cpp・vLLM・Ollama のリリースと、タイトルに `support`・`model`・`quant` のいずれかを含むPRを追います。Hugging Faceでは指定した組織の新着モデル、arXivでは小型言語モデルや量子化に関する論文を収集します。
- **検証の観点**　公式リポジトリや論文、ライセンス原文を照合し、出力品質・推論速度・メモリ使用量への影響、新機能や不具合修正の内容、利用条件を確認します。性能の報告には評価環境を添え、投稿者の測定、第三者による再現、利用者による実測を区別します。

🔵 要検討（追加調査の価値あり） · 🟢 要実測（性能・動作の確認が必要） · 🟡 保留（情報不足） · 🔴 対象外

[検証履歴と詳細レポート](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md) · [運用と復旧](docs/operations.md) · [構成図とテスト](docs/refactoring.md)

## 自動検証レポート（最新から3件）

直近の検証回から検知日時が新しい順に3件を表示します。同時刻なら発生日時が新しい順に並べ、3件未満なら全件を表示します。

<!-- verification-sample:start -->

<p align="right">Updated 2026-12-26 17:35:55（JST）</p>

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Bugfix\]\[Model Loader\] Reject a layerwise reload that misses a stacked-parameter shard](https://github.com/vllm-project/vllm/pull/77967) | \[事実\] vLLMのレイヤー単位の重み再読み込みで、結合パラメータの構成要素が欠けている場合にValueErrorを送出する修正案。PRは未マージ。 | 🔵 要検討 | \[事実\] 投稿者はmacOSのローカル補助プラグインを使用し、CUDA_VISIBLE_DEVICES=""、VLLM_TARGET_DEVICE=cpu、HF_HUB_OFFLINE=1でpytes… |
| New [b13719](https://github.com/ggml-org/llama.cpp/releases/tag/b13719) | \[事実\] llama.cpp b13719は、SYCLのFlash Attentionで共有マスクを走査する際にsequence % ne33を使う修正を収録。PR #35355はマージ済み。 | 🟢 要実測 | \[事実\] Intel Arc Pro B70（Battlemage BMG-G31）、oneAPI 2026.2、Ubuntu 24.04、kernel 6.17、SYCL0でFLASH_ATTN_E… |
| New [b13718](https://github.com/ggml-org/llama.cpp/releases/tag/b13718) | \[事実\] llama.cpp b13718はSYCLのGGML_OP_FLASH_ATTN_EXTでkv_rows（src\[5\]）に対応。PR #33487はマージ済み。 | 🟢 要実測 | \[事実\] 投稿者はIntel Arc Pro B70、SYCL、Muse-Glimmer-30B Q6_K_L、llama-benchの-fa 1で評価し、mtp-benchではDFlash2を併用。… |

<!-- verification-sample:end -->

## ローカルで試す

LinuxまたはWSL2で、Git、Bash、Python 3.10以上を使います。Pythonの外部パッケージは不要です。収集と入力確認までなら検証CLIも不要です。

```bash
git clone https://github.com/takaodan/llm-watch.git
cd llm-watch
./run.sh
cat reports/latest.md
./run_judge.sh --prepare-only --newest-first --limit 3
```

初回は取得した一覧が新着になります。検証入力は `reports/judgments/<実行ID>/input.json` に保存されます。クローンに含まれる過去の候補を除きたい場合は、`--since-hours 24` などで期間を指定してください。

## 検証する

Antigravity CLI（`agy`）、Codex CLI、Gemini CLIのいずれかをインストールし、認証します。[実行権限と設定](docs/operations.md#検証cliの設定)を確認してから、使用するCLIを指定してください。

```bash
./run_judge.sh --backend codex --since-hours 24 --newest-first --limit 3
```

対象がある場合は一次情報をWebで確認し、成功するとローカルの `reports/README.md` とこのREADMEを更新します。手動実行ではGitHubに公開しません。

監視対象は [config.json](config.json)、判定基準は [検証プロンプト](prompts/judge.txt)、出力項目は [JSON Schema](schemas/judgment.schema.json) で確認できます。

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

**[詳細レポート](https://github.com/takaodan/llm-watch/blob/reports/reports/judgments/2026-12-26T173314+0900-4d6e3c14/README.md)**

- **\[Bugfix\]\[Model Loader\] Reject a layerwise reload that misses a stacked-parameter shard：** 未確認 — \[事実\] 収録リリース、GPUでの動作、推論性能、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **b13719：** 未確認 — \[事実\] 他のSYCLデバイスでの正確性、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **b13718：** 未確認 — \[事実\] b13718単体でのempty_slice=1の結果、投稿者と同条件での第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **\[Bugfix\]\[Tool Parser\] Support self-closing DeepSeek DSML invoke tags：** 未確認 — \[事実\] 収録リリース、実モデルを使った推論速度、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。
- **sycl : support F16 input in POOL_1D and POOL_2D：** 未確認 — \[事実\] 収録リリース、実モデルでの動作と速度、メモリ使用量、第三者による再現、利用者による実測は未確認。／\[事実\] モデルの重み公開、ライセンスと商用利用、パラメータ数、量子化版はランタイム変更のため該当なし。／\[事実\] 撤回項目は該当なし。

<!-- verification-summary:end -->
