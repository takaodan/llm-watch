# 検証レポート

**更新：2026-12-25 10:31:14 JST**

[最新の検証](../../README.md)

## New · app/ui: check for model updates against the server's models

**🔴 対象外** · 検証完了

### A. 更新内容と判定

OllamaデスクトップUIのモデル更新確認（modelUpstream）を、アプリ自身のローカルmodelsフォルダではなくサーバーの一覧APIからダイジェストと日付を取得して判定するよう変更するオープンPR（#20554関連、未マージ）。

**判定理由：** \[事実\] [出典](https://github.com/ollama/ollama/pull/20879) (2026-12-25確認) によると、カスタムModel location設定時に更新通知が誤表示されるUI不具合の修正であり、単体テストはWindows 386環境で実施済み、実サーバーとの結合動作確認は未実施。\[推論\] 推論ランタイムの性能・品質・メモリ・新機能・推論不具合のいずれにも該当しないため対象外とする。

**評価環境：** 投稿者環境: Windows (386 build), go test ./app/ui/ ./app/server/ ./app/store/ ./manifest/ (fake registry / fake server)

### B. 性能報告と再現状況

- 投稿者の主張: TestModelUpstreamおよび関連パッケージのgo testがWindows 386ビルドで通過した。[出典](https://github.com/ollama/ollama/pull/20879)

### C. 負の情報

- 複数ランナーを持つモデルではデフォルトフォルダ利用者でもダイジェスト一致による保護が外れ、日付チェックのみになるため、レジストリのpush日だけが更新されると一度pullするまで更新通知が出る。
- PR #17436 と同じハンドラを変更しておりコンフリクトする見込み。
- フルデスクトップアプリを実サーバーに対して実行する確認は未実施。

### D. 未確認事項

- 実サーバー環境でのデスクトップアプリ動作確認
- レビュー・マージ・収録リリースの有無

### E. 次の確認

推論性能への影響がないため個別追跡は不要。UI更新通知の不具合が気になる場合のみマージ・リリースを確認する。

### 出典

- [https://api.github.com/repos/ollama/ollama/pulls/20879](https://api.github.com/repos/ollama/ollama/pulls/20879) · 確認 2026-12-25T10:30:23+09:00 — state=open, merged=False, draft=False, user=mutasim-rehman, created_at=2026-12-24T12:58:13Z。modelUpstreamの更新確認先をサーバー一覧APIへ変更する内容と制限事項・テスト範囲を確認。

## New · \[Feature\]\[Model Loader\] Enable automatic checkpoint prefetch on JuiceFS

**🔵 要検討** · 検証完了

### A. 更新内容と判定

vLLMのsafetensors_weights_iteratorでfuse.juicefsを認識済みネットワークファイルシステムに追加し、チェックポイント総サイズが利用可能RAMの90%以内に収まる場合にバックグラウンド自動プリフェッチを有効化するオープンPR（未マージ）。

**判定理由：** \[事実\] [出典](https://github.com/vllm-project/vllm/pull/77518) (2026-12-25確認) で、JuiceFS上のコールドロード時間がプリフェッチ無効時の104.741365秒から有効時40.506345秒（約2.6倍高速）へ短縮したと投稿者が報告している。\[推論\] ネットワークFS上の起動時間短縮に有効な機能追加だが、未マージかつ実測はv0.35.0への手動フラグ指定による代替測定であるため要検討とする。

**評価環境：** 投稿者測定: Kubernetes, NVIDIA L20 48 GB, 128 GiB host RAM, JuiceFS CSI v0.34.0 / juicedata/mount:ce-v1.4.2, vllm/vllm-openai:v0.35.0, Python 3.14, Qwen/Qwen3.6-27B-FP8 (28.75 GiB, 66 safetensors shards)

### B. 性能報告と再現状況

- 投稿者の主張: コールドJuiceFS（8Gi CSI mount limit）でプリフェッチなし（gpu-003）は104.741365秒、あり（gpu-001）は40.506345秒（プリフェッチ自体は39.55秒）で約2.6倍高速化。[出典](https://github.com/vllm-project/vllm/pull/77518)
- 投稿者の主張: 48Gi mount limitでの3 podコールドベンチではModel loading tookが32.35s / 32.58s / 34.32s、ウォームキャッシュ時は4.84s–4.88s。[出典](https://github.com/vllm-project/vllm/pull/77518)
- 第三者による再現: 未調査。

### C. 負の情報

- CIには実JuiceFS FUSEマウントがなく、モックのみのテストファイルは追加されていない。
- GPU実測は本PRのブランチではなくv0.35.0（#68105以前）に--safetensors-load-strategy=prefetchを指定した代替検証。

### D. 未確認事項

- 第三者による再現の有無
- マージ・収録リリースの有無
- 本PRコミットc878350自体での実環境ベンチマーク

### E. 次の確認

マージと収録リリースを待ち、JuiceFS利用環境がある場合はデフォルト設定でのコールドロード時間とメモリ圧迫を確認する。

### 出典

- [https://api.github.com/repos/vllm-project/vllm/pulls/77518](https://api.github.com/repos/vllm-project/vllm/pulls/77518) · 確認 2026-12-25T10:30:23+09:00 — state=open, merged=False, draft=False, user=pandacooming, updated_at=2026-12-24T12:15:15Z。fuse.juicefs追加の内容とNVIDIA L20上でのコールド/ウォームロード測定ログを確認。

## New · \[ROCm\]\[Quantization\] Run Quark MXFP4 experts on AITER's W4A16 kernel on gfx942

**🟢 要実測** · 検証完了

### A. 更新内容と判定

ROCm gfx942 (MI300X/MI325X) でVLLM_ROCM_USE_AITER=1時、512 expertsかつAITERにチューニング済み設定があるQuark MXFP4 SiLU expertsにAITER_TRITON_MXFP4_BF16カーネルを適用し、該当幅で中間サイズパディングを256から128へ変更するDraft PR（未マージ）。

**判定理由：** \[事実\] [出典](https://github.com/vllm-project/vllm/pull/77524) (2026-12-25確認) ではMI300X上の単一MoE層ベンチマークで1.15-28.7x高速化およびFP64比相対誤差の大幅低下が報告されている一方、一部モデル・形状での速度低下と精度微低下も記載されている。\[推論\] 性能・精度両面の影響が大きいがDraft状態かつ外部PR（ROCm/aiter#10157）依存であるため、要実測として経過観察と実モデルでの確認が必要。

**評価環境：** 投稿者測定: MI300X 1 GPU, vllm/vllm-openai-rocm:nightly (vLLM g124544149, torch 2.14.0+rocm10.1.0), Qwen3.5-397Bサイズ単一MoE層（ランダム重み・通信なし）およびamd/Qwen3-Coder-Next-MXFP4 (offline LLM, max_num_seqs=128, greedy)

### B. 性能報告と再現状況

- 投稿者の主張: Qwen3.5-397B相当の単一MoE層・224セル（1〜65,536トークン）で1.15-28.7x高速化し、FP64比の行ごと相対誤差中央値が0.20-0.23から0.0024-0.0036へ改善。[出典](https://github.com/vllm-project/vllm/pull/77524)
- 投稿者の主張: TP 8での128パディングによりexpertメモリが半減し、commit 1単体比で1.05-1.41x高速化。[出典](https://github.com/vllm-project/vllm/pull/77524)
- 第三者による再現: 未調査。

### C. 負の情報

- Draft PRでありROCm/aiter#10157の設定に依存する。
- amd/Qwen3-Coder-Next-MXFP4でmoe_backend="aiter"を強制すると、負荷時スループットが8.69から7.28 questions/s (0.84x)へ低下し、GSM8K 5-shot (956問) も0.915から0.909へ微低下。
- GLM-4.6のTP 4形状では128パディングが1,024トークン以上で0.69-0.81xと遅くなる。

### D. 未確認事項

- ROCm/aiter#10157のマージ状況
- Qwen3.5-397B実モデル・通信あり環境でのエンドツーエンド性能と精度
- 第三者による再現の有無

### E. 次の確認

ROCm/aiter#10157と本PRのDraft解除・マージ状況を確認し、gfx942実機で実モデルのエンドツーエンド性能・精度を計測する。

### 出典

- [https://api.github.com/repos/vllm-project/vllm/pulls/77524](https://api.github.com/repos/vllm-project/vllm/pulls/77524) · 確認 2026-12-25T10:30:23+09:00 — state=open, merged=False, draft=True, user=kevinwang-gfx9。AITER_TRITON_MXFP4_BF16適用条件、MI300X単一MoE層ベンチマーク表、負の結果（Qwen3-Coder-Next-MXFP4、GLM-4.6）を確認。

## New · \[Bugfix\]\[RL\] Use pinned memory for auxiliary output copies on supported accelerators

**🔵 要検討** · 検証完了

### A. 更新内容と判定

RL向け補助出力（routed expert IDs等）のコピーにおいて、src.is_cudaのみに限定されていたpinned memory割り当てとnon_blocking転送を、pinned memoryをサポートする他アクセラレータへ拡張し、CPU/アクセラレータ混在時のリングスロット再利用不具合を修正するオープンPR（未マージ）。

**判定理由：** \[事実\] [出典](https://github.com/vllm-project/vllm/pull/77535) (2026-12-25確認) で、vLLM-Ascend環境（Qwen4-35B-A3B BF16 TP4）のrouted expert出力有効時にバッチ時間が5.951 sから4.329 s (-27.27%)へ短縮し、出力スループットが1,720.66から2,365.70 output tokens/s (+37.49%)へ向上したと報告されている。\[推論\] 非CUDAアクセラレータでのRL実行時のボトルネック解消として有用であり、要検討とする。

**評価環境：** 投稿者測定: Qwen4-35B-A3B BF16, TP=4, vLLM 99330f37 + vLLM-Ascend 60eefc2a, Python 3.12.13, 40 GSM8K prompts (3,192 input tokens, 256 greedy output tokens)

### B. 性能報告と再現状況

- 投稿者の主張: routed expert output有効時のバッチ時間が5.951 s → 4.329 s (-27.27%)、スループットが1,720.66 → 2,365.70 output tokens/s (+37.49%)。無効時の差は0.16%。[出典](https://github.com/vllm-project/vllm/pull/77535)
- 投稿者の主張: CPUテストスイート225件（新規streamテスト3件含む）が通過。[出典](https://github.com/vllm-project/vllm/pull/77535)
- 第三者による再現: 未調査。

### C. 負の情報

- 9659832750ccおよび0f4e92508984とピン留めvLLM-Ascend (60eefc2a) の組み合わせでは、#75728によるvllm.v1.sampleの移動により推論開始前に停止する。
- CUDA実機でのローカルテストは未実施。

### D. 未確認事項

- 現在のmainでの実機性能（診断測定は固定リビジョン99330f37で実施）
- 第三者による再現の有無
- マージ・収録リリースの有無

### E. 次の確認

マージ状況およびvLLM-Ascend側の#75728追従を確認し、必要なら対応アクセラレータ実機でRL補助出力の転送性能を検証する。

### 出典

- [https://api.github.com/repos/vllm-project/vllm/pulls/77535](https://api.github.com/repos/vllm-project/vllm/pulls/77535) · 確認 2026-12-25T10:30:23+09:00 — state=open, merged=False, draft=False, user=wangx700。pinned memory拡張とスロット再利用不具合修正の内容、Ascend環境でのR3診断結果と制約を確認。

## New · v0.36.0rc2

**🟡 保留** · 検証完了

### A. 更新内容と判定

vllm-project/vllm のリリース候補タグ v0.36.0rc2。

**判定理由：** \[事実\] [出典](https://github.com/vllm-project/vllm/releases/tag/v0.36.0rc2) (2026-12-25確認) はHTTP 200で到達可能（タイトル: Release v0.36.0rc2 · vllm-project/vllm · GitHub）だが、GitHub API (/releases/tags/v0.36.0rc2) はHTTP 404を返し、HTML本文からもリリースノート詳細を抽出できなかった。\[推論\] 変更内容が確認できないため保留とする。

**評価環境：** 未確認（リリースノート本文未取得）

### B. 性能報告と再現状況

- 第三者による再現: 未調査。

### C. 負の情報

- GitHub API /repos/vllm-project/vllm/releases/tags/v0.36.0rc2 がHTTP 404 Not Foundを返した。

### D. 未確認事項

- v0.36.0rc2の変更内容・収録PR一覧・破壊的変更の有無
- プレリリース扱い・ドラフト解除状態の詳細

### E. 次の確認

リリースノートが公開されたタイミングで再度取得し、変更点と検証対象PRの収録有無を確認する。

### 出典

- [https://github.com/vllm-project/vllm/releases/tag/v0.36.0rc2](https://github.com/vllm-project/vllm/releases/tag/v0.36.0rc2) · 確認 2026-12-25T10:30:23+09:00 — HTTP 200。ページタイトルが Release v0.36.0rc2 · vllm-project/vllm · GitHub であることを確認。ただしmarkdown-body要素は抽出できず本文内容は未確認。
- [https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.36.0rc2](https://api.github.com/repos/vllm-project/vllm/releases/tags/v0.36.0rc2) · 確認 2026-12-25T10:30:23+09:00 — HTTP 404 Not Found。

## 入力と記録

[入力](input.json) · [メタデータ取得](verify.jsonl) · [プロンプト](prompt.txt) · [検証結果JSON](result.json) · [実行記録](manifest.json)
