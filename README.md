# LLM Watch

LLM Watchは、LLMと推論ランタイムの更新を追い、追加調査や実機評価の価値がある候補を日次レポートにまとめます。複数のサイトを巡回する手間を減らし、どの更新を手元の環境で試すかを、根拠と評価条件を見ながら選べます。

- **収集対象**　GitHubでは llama.cpp・vLLM・Ollama のリリースと、タイトルに `support`・`model`・`quant` のいずれかを含むPRを追います。Hugging Faceでは指定した組織の新着モデル、arXivでは小型言語モデルや量子化に関する論文を収集します。
- **検証の観点**　公式リポジトリや論文、ライセンス原文を照合し、出力品質・推論速度・メモリ使用量への影響、新機能や不具合修正の内容、利用条件を確認します。性能の報告には評価環境を添え、投稿者の測定、第三者による再現、利用者による実測を区別します。

🔵 要検討（追加調査の価値あり） · 🟢 要実測（性能・動作の確認が必要） · 🟡 保留（情報不足） · 🔴 対象外

## 自動検証レポート（最新から3件）

直近の検証回から検知日時が新しい順に3件を表示します。同時刻なら発生日時が新しい順に並べ、3件未満なら全件を表示します。

<!-- verification-sample:start -->

<p align="right">Updated 2026-12-27 10:31:11（JST）</p>

| 新着 | 更新内容 | 判定 | 評価環境 |
| --- | --- | --- | --- |
| New [\[Rust Frontend\]\[Multimodal\] Support image and video inputs for Muse Glimmer](https://github.com/vllm-project/vllm/pull/78132) | \[事実\] vLLMのRustフロントエンド（vllm-chat）に、Muse Glimmer（model_type: "muse_glimmer"、1.0および1.5系）の画像・動画入力を扱うMuseGlimmerSpecとMuseGlimmerVisionProcessorを追… | 🔵 要検討 | \[事実\] 投稿者ローカル検証: macOS Apple Silicon、cargo 1.95.0、commit a76c27b868beb17699e9edc48d859b23288ffe11。car… |
| New [\[Bugfix\]\[MoE\]\[LoRA\] Stash unquantized hidden states during Triton MoE warmup](https://github.com/vllm-project/vllm/pull/78129) | \[事実\] FP8 MoEモデルを--enable-lora付きで起動した際、Triton MoEウォームアップ（vllm/model_executor/warmup/triton_moe_warmup.py）がFP8量子化済みhidden_statesをそのまま渡し、_fused… | 🟢 要実測 | \[事実\] 投稿者ローカル検証: CPUユニットテスト（commit 10b5f6aeeabc21d24e16ef847b2adfa890b24a83）。pytest tests/model_execu… |
| New [b13723](https://github.com/ggml-org/llama.cpp/releases/tag/b13723) | \[事実\] llama.cppプレリリースb13723。VulkanバックエンドのGATED_DELTA_NETシェーダーで、トークンごとの2回のsubgroup reductionをvec3の1回に統合する変更（#35618）を含む。NVIDIAコンパイラの性能問題も回避すると記… | 🟢 要実測 | \[事実\] Vulkanバックエンド。リリースノート記載の測定環境はRTX 5090およびRTX 4070（KDA prefill op time、Kimi-Linear-48B-A3B IQ1_M、Q… |

<!-- verification-sample:end -->

[検証履歴と詳細レポートを見る](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md)

## 主な機能

- **収集**　取得済みの候補を除き、新着を記録します。
- **検証**　検証CLIが一次情報を確認し、判定理由・出典・未確認事項をMarkdownにまとめます。
- **公開・通知**　定期実行でGitHubにレポートを公開できます。Chabotへの通知も任意で設定できます。

## 動作環境

| 用途 | 必要なもの |
| --- | --- |
| 収集・入力確認 | LinuxまたはWSL2、Git、Bash、Python 3.10以上、インターネット接続 |
| 一次情報の検証 | 認証済みのAntigravity CLI（`agy`）、Codex CLI、Gemini CLIのいずれか |
| 定期実行・公開（任意） | cron、GitHubへのpush権限、README同期用のGitHub Actions |

収集・検証にはGPUもPythonの外部パッケージも不要です。GitHub APIの利用上限を緩和する場合は、環境変数 `GITHUB_TOKEN` を設定します。

## ローカルで試す

### セットアップと収集

検証CLIを導入する前に、新着一覧と検証候補を確認できます。

```bash
git clone https://github.com/takaodan/llm-watch.git
cd llm-watch
./run.sh
cat reports/latest.md
./run_judge.sh --prepare-only --since-hours 24 --newest-first --limit 3
```

初回は取得した一覧が新着になります。上の例では、直近24時間に検知した未検証の候補があれば、最新3件までを `reports/judgments/<実行ID>/input.json` に保存します。

### 検証する

使用するCLIをインストールして認証し、[実行権限と設定](docs/operations.md#検証cliの設定)を確認してください。次はCodex CLIで検証する例です。

```bash
./run_judge.sh --backend codex --since-hours 24 --newest-first --limit 3
```

成功すると、ローカルの `reports/README.md` に検証サマリーと履歴、このREADMEに最新3件までが表示されます。手動実行ではGitHubに公開しません。

### 定期実行とカスタマイズ

このリポジトリでは6時間ごとに収集し、毎日10:30（JST）に直近24時間の候補を新しい順に最大5件検証します。定期実行には別途[cronと公開先の設定](docs/operations.md#定期実行と公開)が必要です。

監視対象とモデルは [config.json](config.json)、判定基準は [検証プロンプト](prompts/judge.txt) で変更できます。

## 利用上の注意

- 検証は公開情報の照合です。手元の機器での性能や動作は、別途実測してください。
- 期間や件数の上限により、収集した候補の一部は未検証のまま残ります。
- 検証CLIの利用枠や料金は契約によって異なります。既定の `agy` はツール実行時の許可確認を省略します。

## 関連ドキュメント

- [運用・障害復旧・Chabot通知](docs/operations.md)
- [システム構成と回帰テスト](docs/refactoring.md)
- [検証結果のJSON Schema](schemas/judgment.schema.json)
