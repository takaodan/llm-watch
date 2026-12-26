# LLM動向 監視環境 構築ドキュメント

版 v0.2 / 作成 2026-12-03 / 対象: 軽量かつ高品質なLLMエンジン(推論ランタイム)とモデルの一次情報を、いち早く定期取得する環境

## 0. 読み方

本書のラベルは次の意味です。

- **\[事実\]** 本書の作成中に実際に確認した値、またはあなたが提示した値
- **\[推論\]** 推論に基づく内容。実測による確認が必要
- **\[未確認\]** 確認していない。実行時に確認する手順を併記する

動作確認したソース一式は `llm-watch-v0.2.tar.gz` として別途添付しています。本書のコードは、その内容と同一です。

## 1. 目的と設計判断

| 判断 | 理由 |
| --- | --- |
| 速報と判断を2層に分ける(検知層 / 検証層) | 速さと確度は同じ工程では両立しない \[推論\] |
| 検知層はLLMを使わないPythonスクリプトにする | 検知に必要なのは新着の取得と差分検出だけ。LLMを挟むとURL・日時を捏造するリスクが入る \[推論\] |
| 根拠は一次ソースのみ。SNSは検知のトリガーに限る | 要件「推測を事実として書かない」を守るため |
| 対象はCPU・GPU・各種アクセラレータを含むモデルとランタイム | 特定マシンの適合判定と動向の価値判断を分ける。i5-14400は実測環境の一例で、対象の制限ではない |

SNS・研究者アカウント・コミュニティ掲示板は、取得仕様を確認できていないため実装していません。

## 2. 実行環境(どこで何を動かすか)

| 役割 | 実行場所 | 状態 |
| --- | --- | --- |
| 検知層 `detect.py` | 常時稼働の機械が望ましい。Ubuntuサーバーなら cron。常時稼働にできない場合は WSL + Windowsのタスクスケジューラ | Ubuntuサーバーを常時稼働にできるかは未回答。このため両方の手順を記載する |
| 計測(`llama-bench`) | WSL(i5-14400 / 32GB)で手動実行 | 基準モデルが未決のため未着手 |
| 判断層(第三者再現の確認・最終比較) | 未決 | §9 を参照 |

- &#91;事実\] 定期実行は、実行する機械が起動している間しか動きません。Winマシンは電源オフやスリープがあり得ます。
- &#91;推論\] 常時稼働の機械でcronを使うのが、取りこぼしが最も少ない構成です。
- コンテナは使いません。`detect.py` は標準ライブラリだけで動き、隔離すべき依存関係がありません。計測は条件を減らすほど解釈が単純になります \[推論\]。

## 3. 情報源と、本書作成時の検証状況

| 層 | ソース | 取得先(形式) | 検証結果 |
| --- | --- | --- | --- |
| 検知 | GitHub Releases フィード | `https://github.com/{repo}/releases.atom` | \[事実\] 3リポジトリで取得成功(各10件)。実応答のパース結果に、空のURL・タイトル・時刻がないことを確認 |
| 検知 | GitHub Pulls API | `https://api.github.com/repos/{repo}/pulls?state=all&sort=created&direction=desc&per_page=30` | \[事実\] 実行時の環境では3リポジトリとも HTTP 403(RateLimit-Remaining=0)。トークンなしでの取得は未確認。\[未確認\] トークン付きでの動作 |
| 検知 | Hugging Face モデル一覧API | `https://huggingface.co/api/models?author={組織}&sort=createdAt&direction=-1&limit=20` | \[未確認\] 実行時の環境からは許可ドメイン外のため名前解決できず、取得できなかった。パーサは合成データでのみ確認 |
| 検知 | arXiv API | `https://export.arxiv.org/api/query?search_query=...&sortBy=submittedDate&sortOrder=descending` | \[未確認\] 同上 |
| 検証 | Hugging Face モデル詳細API | `https://huggingface.co/api/models/{id}` | \[未確認\] 同上。項目が無い場合は「未確認」と出力する実装 |

Hugging Face と arXiv は、あなたの環境での初回実行(§5 の手順4)の `FAIL` 行で、取得できるかを確認してください。

## 4. 作成中に見つけて直した問題と、実測した値

**修正した欠陥**

- &#91;事実\] 単体テストで、レポート見出しにも `[未検証]` が入っていると判明。後続処理で行頭ラベルを検索すると見出しが混ざるため、見出しを `## 1. 新着(各行の先頭ラベルが未検証を示す)` に変更した。
- &#91;事実\] 前回提示した `mkdir -p ~/llm-watch/{state,reports,logs}` は、bash 以外のシェルでは展開されない。今回の作業環境で実際に、波括弧つきの名前のディレクトリが作られた。本書では展開を使わず、`detect.py` も不足ディレクトリを自動作成する。

**前回版から追加した機能**

- `--baseline`: 現在の一覧を既読にするだけで、初回の大量出力を避ける
- 取得のリトライ(最大3回)と、HTTPエラー時のレート制限残数の表示
- 全ソース失敗の実行では、既読状態を更新しない(取りこぼしを防ぐ)
- 各行に、発生源での時刻と、取得時刻の両方を記録(検知の遅れを後で測れる)
- `reports/items.jsonl` に機械可読な記録を追記
- パース処理を純粋関数に分離し、単体テスト10件を追加

**実測した値**

- &#91;事実\] 2026-12-03 00:27 UTC ごろに取得したReleasesフィードの10件が覆う期間は、llama.cpp が約12.5時間、vllm が約729時間、ollama が約292時間だった。
- &#91;推論\] llama.cpp はビルド単位で頻繁にリリースされるため、24時間おきの実行ではフィードの10件を超えて取りこぼす可能性がある。実行間隔は6時間以内を推奨する。これは1回の標本に基づく。
- &#91;事実\] フィードの時刻は `updated` で、公開時刻とは限らない。取得結果の並びは、時刻順ではなかった。このため、記録上の「発生時刻」は更新時刻を指す。
- &#91;事実\] llama.cpp のリリースは `bNNNN` 形式のビルドで、タイトルのみで内容の説明がないものがある。モデル対応の情報は、Pulls API(トークン必要)側で取る設計になっている。
- &#91;事実\] 単体テスト10件はすべて成功。ただしフィクスチャは仕様をもとに作成した合成データで、実サービスの応答そのものではない。

## 5. セットアップ手順(WSL / Ubuntu 共通)

**手順1: 前提の確認**

Windows側(PowerShell)で、ディストリビューション名を確認します。

```
wsl -l -v
```

WSL内で、実行環境とリソースを確認します。

```bash
python3 --version   # テスト環境は 3.12.3。他のバージョンは未テスト
free -h             # WSLに割り当てられたメモリ(基準測定に使う)
lscpu               # コア数・スレッド数
```

**手順2: 配置**

添付の `llm-watch-v0.2.tar.gz` をWSLから見える場所に置き、展開します。WindowsのCドライブは、WSLでは `/mnt/c` から参照できます。配置先は \~/projects/llm-watch です。detect.py の既定の置き場所もここで、変える場合は環境変数 LLM\_WATCH\_HOME で指定します。

```bash
mkdir -p ~/projects
cp /mnt/c/Users/<ユーザー名>/Downloads/llm-watch-v0.2.tar.gz ~/
tar xzf ~/llm-watch-v0.2.tar.gz -C ~/projects
cd ~/projects/llm-watch
ls
```

**手順3: 単体テスト**

```bash
python3 -m unittest discover -s tests -v
```

10件すべて `ok` であることを確認します。

**手順4: 初回の baseline 実行**

GitHub のトークンを使う場合は、先に設定します。トークンはスクリプトに書かず、権限600のファイルに置きます。

```bash
echo 'export GITHUB_TOKEN=ここにトークン' > ~/.llm-watch.env
chmod 600 ~/.llm-watch.env
. ~/.llm-watch.env
python3 detect.py --baseline
```

出力の `## 0. 取得結果` を読みます。

- `OK` の行: 取得できたソース
- `FAIL` の行: 取得できなかったソース。理由が `HTTP 403` ならレート制限またはトークンの不備、`URLError` ならネットワークの問題
- `FAIL` のソースは、原因を直すまで監視対象に入っていない。`detect.py` は、その状態でも他のソースを処理する

**手順5: 通常実行**

```bash
./run.sh
cat reports/latest.md
tail -n 20 logs/run.log
```

新着は `reports/latest.md` の `[未検証]` で始まる行に出ます。

**手順6: 検証層の事実取得**

新着に出たHugging Faceのリポジトリについて、実在・ライセンスタグ・パラメータ数・GGUFの有無を取得します。

```bash
python3 verify.py 組織名/リポジトリ名
```

取れない項目は `未確認` と出力されます。ライセンスの商用利用可否は、出力の `license_text_url` の原文を読んで判断してください。タグだけでは判断しません。

## 6. ソースコード

以下は、単体テスト10件が成功した版と同一です。単体テスト `tests/test_detect.py`(約4.5KB)は、添付の tar.gz にのみ含めています。

### 6.1 config.json(監視対象の設定)

`github_repos`、`hf_authors`、`pr_keywords`、`arxiv_query` は初期設定です。「最も影響力のある発生源」であることは確認していません。数日運用して、見落としとノイズを見ながら編集してください。

```json
{
  "github_repos": ["ggml-org/llama.cpp", "vllm-project/vllm", "ollama/ollama"],
  "pr_keywords": ["support", "model", "quant"],
  "hf_authors": ["Qwen", "google", "meta-llama", "microsoft", "mistralai",
                 "HuggingFaceTB", "deepseek-ai", "ibm-granite", "LiquidAI", "allenai"],
  "arxiv_query": "cat:cs.CL AND (all:\"small language model\" OR all:quantization)",
  "sleep_between_sources_sec": 3
}
```

### 6.2 detect.py(検知層)

```python
#!/usr/bin/env python3
"""llm-watch detect.py v0.2 - 検知層。評価・推奨はしない。
記録するのは: 内容 / URL / 発生源での発生時刻 / 取得時刻 / 種別 だけ。
使い方:
  python3 detect.py             通常実行(新着だけをレポートに出す)
  python3 detect.py --baseline  現在の一覧を既読にするだけ(初回の洪水を避ける)
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(os.environ.get("LLM_WATCH_HOME", str(Path.home() / "projects" / "llm-watch")))
STATE = BASE / "state" / "seen.json"
OUT = BASE / "reports"
UA = {"User-Agent": "llm-watch/0.2"}
NS = {"a": "http://www.w3.org/2005/Atom"}


# ---------- 取得(ネットワーク) ----------
def get(url, headers=None, tries=3):
    h = dict(UA)
    h.update(headers or {})
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            remain = e.headers.get("X-RateLimit-Remaining", "-") if e.headers else "-"
            last = f"HTTP {e.code} (RateLimit-Remaining={remain})"
            if e.code in (400, 401, 403, 404):  # 再試行しても変わらない
                break
        except Exception as e:  # noqa: BLE001
            last = f"{type(e).__name__}: {e}"
        time.sleep(2 * (i + 1))
    raise RuntimeError(last)


# ---------- パース(純粋関数。テスト対象) ----------
def parse_atom_releases(data, repo):
    root = ET.fromstring(data)
    out = []
    for e in root.findall("a:entry", NS):
        link = e.find("a:link", NS)
        out.append({
            "key": e.findtext("a:id", namespaces=NS),
            "title": e.findtext("a:title", namespaces=NS),
            "url": link.get("href") if link is not None else "",
            "kind": f"GitHub release: {repo}",
            "event_time": e.findtext("a:updated", namespaces=NS) or "",
        })
    return out


def parse_prs(data, repo, keywords):
    out = []
    for p in json.loads(data):
        title = p.get("title", "")
        if any(k in title.lower() for k in keywords):
            out.append({
                "key": str(p["number"]),
                "title": title,
                "url": p.get("html_url", ""),
                "kind": f"GitHub PR: {repo}",
                "event_time": p.get("created_at", ""),
            })
    return out


def parse_hf(data, author):
    out = []
    for m in json.loads(data):
        out.append({
            "key": m["id"],
            "title": m["id"],
            "url": f"https://huggingface.co/{m['id']}",
            "kind": f"HF repo: {author}",
            "event_time": m.get("createdAt", ""),
        })
    return out


def parse_arxiv(data):
    root = ET.fromstring(data)
    out = []
    for e in root.findall("a:entry", NS):
        i = e.findtext("a:id", namespaces=NS)
        out.append({
            "key": i,
            "title": " ".join((e.findtext("a:title", namespaces=NS) or "").split()),
            "url": i,
            "kind": "arXiv",
            "event_time": e.findtext("a:published", namespaces=NS) or "",
        })
    return out


# ---------- ソースごとの取得 ----------
def build_jobs(cfg):
    jobs = []
    tok = os.environ.get("GITHUB_TOKEN")
    gh_headers = {"Accept": "application/vnd.github+json"}
    if tok:
        gh_headers["Authorization"] = "Bearer " + tok
    for r in cfg["github_repos"]:
        jobs.append((f"rel:{r}", lambda r=r: parse_atom_releases(
            get(f"https://github.com/{r}/releases.atom"), r)))
        jobs.append((f"pr:{r}", lambda r=r: parse_prs(
            get(f"https://api.github.com/repos/{r}/pulls?state=all&sort=created"
                f"&direction=desc&per_page=30", gh_headers), r, cfg["pr_keywords"])))
    for a in cfg["hf_authors"]:
        q = urllib.parse.urlencode({"author": a, "sort": "createdAt",
                                    "direction": -1, "limit": 20})
        jobs.append((f"hf:{a}", lambda a=a, q=q: parse_hf(
            get(f"https://huggingface.co/api/models?{q}"), a)))
    q = urllib.parse.urlencode({"search_query": cfg["arxiv_query"],
                                "sortBy": "submittedDate", "sortOrder": "descending",
                                "max_results": 30})
    jobs.append(("arxiv", lambda: parse_arxiv(
        get(f"https://export.arxiv.org/api/query?{q}"))))
    return jobs


def save_json_atomic(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)


def run(cfg, baseline=False, jobs=None):
    seen = set(json.loads(STATE.read_text(encoding="utf-8"))) if STATE.exists() else set()
    jobs = jobs if jobs is not None else build_jobs(cfg)
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    status, lines, new_items, ok = [], [], [], 0
    for name, fn in jobs:
        try:
            items = fn()
        except Exception as e:  # noqa: BLE001
            status.append(f"FAIL {name}: {e}")
            continue
        ok += 1
        new = 0
        for it in items:
            k = f"{name}|{it['key']}"
            if k in seen:
                continue
            seen.add(k)
            new += 1
            if not baseline:
                lines.append(f"[未検証] {it['title']} / {it['url']} / "
                             f"発生:{it['event_time'] or '不明'} / 取得:{now} / {it['kind']}")
                new_items.append(dict(it, fetched=now, source=name))
        status.append(f"OK   {name} (取得{len(items)}件, 新規{new}件)")
        time.sleep(cfg.get("sleep_between_sources_sec", 3))
    body = ("## 0. 取得結果\n" + "\n".join(status) + "\n\n## 1. 新着(各行の先頭ラベルが未検証を示す)\n"
            + ("\n".join(lines) if lines else ("(baseline実行のため出力なし)" if baseline else "なし")) + "\n")
    if ok:  # 1つも取得できなかった実行では既読にしない
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / (now.replace(":", "") + ".md")).write_text(body, encoding="utf-8")
        (OUT / "latest.md").write_text(body, encoding="utf-8")
        if new_items:
            with (OUT / "items.jsonl").open("a", encoding="utf-8") as f:
                for it in new_items:
                    f.write(json.dumps(it, ensure_ascii=False) + "\n")
        save_json_atomic(STATE, sorted(seen))
    return body, ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", action="store_true")
    args = ap.parse_args()
    cfg = json.loads((BASE / "config.json").read_text(encoding="utf-8"))
    body, ok = run(cfg, baseline=args.baseline)
    print(body)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
```

### 6.3 verify.py(検証層のうち機械的に取れる事実)

```python
#!/usr/bin/env python3
"""llm-watch verify.py v0.2 - 検証層のうち機械的に取れる事実だけを取得する。
使い方: python3 verify.py Qwen/xxx google/yyy
出力: 1リポジトリ1行のJSON。取れない項目は「未確認」。判断はしない。
"""
import json
import sys
import urllib.request
from datetime import datetime, timezone


def fetch(rid):
    url = f"https://huggingface.co/api/models/{rid}"
    req = urllib.request.Request(url, headers={"User-Agent": "llm-watch/0.2"})
    return url, json.loads(urllib.request.urlopen(req, timeout=30).read())


def summarize(rid, url, m, fetched):
    files = [s.get("rfilename", "") for s in m.get("siblings", [])]
    st = m.get("safetensors") or {}
    return {
        "repo": rid, "source": url, "fetched": fetched,
        "license_tags": [t for t in m.get("tags", []) if t.startswith("license:")],
        "license_text_url": f"https://huggingface.co/{rid}/raw/main/LICENSE",
        "safetensors_total_params": st.get("total", "未確認"),
        "gguf_in_repo": any(f.endswith(".gguf") for f in files),
        "downloads": m.get("downloads", "未確認"),
        "lastModified": m.get("lastModified", "未確認"),
    }


def main(ids):
    for rid in ids:
        try:
            url, m = fetch(rid)
        except Exception as e:  # noqa: BLE001
            print(json.dumps({"repo": rid, "error": f"取得失敗 {e}"}, ensure_ascii=False))
            continue
        fetched = datetime.now(timezone.utc).isoformat(timespec="seconds")
        print(json.dumps(summarize(rid, url, m, fetched), ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
```

### 6.4 run.sh(定期実行の入口)

```bash
#!/usr/bin/env bash
# cron / タスクスケジューラ から呼ぶ入口。ログは logs/run.log に追記する。
# GITHUB_TOKEN は ~/.llm-watch.env に `export GITHUB_TOKEN=...` として置く(chmod 600)。
cd "$(dirname "$0")" || exit 1
mkdir -p logs
[ -f "$HOME/.llm-watch.env" ] && . "$HOME/.llm-watch.env"
{ echo "=== $(date -u +%FT%TZ) ==="; python3 detect.py; echo "exit=$?"; } >> logs/run.log 2>&1
```

実行権限を付けます。

```bash
chmod +x ~/projects/llm-watch/run.sh
```

## 7. 定期実行

### 7.1 A案: Ubuntuサーバー(cron)

cronには、収集だけをJSTの0時・6時・12時・18時に実行する設定を登録しています。検証ジョブ（`run_judge.sh`）は登録していません。Codexの利用枠を消費しないよう、収集と検証を別ジョブにしています。

```bash
crontab -e
```

開いたエディタに、次の1行を追加します。毎日0・6・12・18時の0分に実行します。

```
0 */6 * * * /home/<ユーザー名>/projects/llm-watch/run.sh
```

- &#91;事実\] 実行時刻は、そのサーバーのタイムゾーンで決まります。サーバーのタイムゾーンは未確認です。
- &#91;事実\] `run.sh` は `python3` を引数なしで呼びます。cron の PATH に `python3` が無い場合は動きません。初回は次回実行後に `logs/run.log` を確認してください。

### 7.2 B案: WSL + Windowsのタスクスケジューラ

PowerShell(またはコマンドプロンプト)で、タスクを登録します。

```
schtasks /Create /TN "llm-watch" /SC HOURLY /MO 6 /TR "wsl.exe -d Ubuntu -- /home/<ユーザー名>/projects/llm-watch/run.sh"
```

`Ubuntu` は、手順1の `wsl -l -v` で表示された名前に合わせます。登録後、すぐに1回動かして結果を確認します。

```
schtasks /Run /TN "llm-watch"
```

- &#91;事実\] 最大の検知遅延は、実行間隔(上の例では6時間)で決まります。
- &#91;事実\] PCの電源が切れている間やスリープ中は実行されません。スリープ解除や取りこぼし時の再実行は、タスクスケジューラの設定画面で確認してください（設定項目名は未確認です）。
- `run.sh` が `~/.llm-watch.env` を読むため、トークンはタスクスケジューラ経由でも使われます。

### 7.3 実行間隔

§4 の実測(llama.cpp のフィードの10件が約12.5時間分)に基づき、6時間以内を推奨します。\[推論\] 1回の標本であり、リリース頻度が上がれば取りこぼしの余地が出ます。

## 8. 運用手順

毎回の確認は次の順で行います。

1. `reports/latest.md` の `## 0. 取得結果` で、`FAIL` の行がないかを見る。あれば `logs/run.log` で理由を見る。
2. `## 1.` の `[未検証]` で始まる行から、気になる候補を選ぶ。
3. Hugging Face の候補は `verify.py` で事実を取得する。
4. 候補を §9 の判断層プロンプトに渡して、第三者再現の確認と比較を行う。
5. 週に1回、`config.json` の監視対象を見直す。見落としがあれば追加し、ノイズが多い対象は外す。

検知の遅れは、`reports/items.jsonl` の各行の `event_time`(発生源での時刻)と `fetched`(取得時刻)の差で測れます。この差が、実行間隔を大きく超えていないことを確認します。

## 9. 判断層のプロンプト

検証層のうち、第三者再現の確認、ベンダー主張との照合、基準モデルとの比較は、スクリプトでは行っていません。これらは、Web取得ができるAIに、下記のプロンプトと、検知レポート・`verify.py` の出力を渡して実行します。実行するAIは、まだ決めていません。

```
# 役割
あなたはLLM動向の検証アナリストです。入力として与えられた「検知レポート」と「verify.pyの出力」だけを使い、候補を検証・分類します。

# 前提パラメータ
- 対象範囲: CPU・GPU・各種アクセラレータを含むLLMモデルと推論ランタイム。音声等の用途も含む
- 比較環境: 候補ごとに出典のハードウェア・バックエンド・評価条件を記録。特定マシンへの適合は採用時に別途確認
- 利用者の実測環境: [実測を行う場合に記録。対象範囲の制限には使わない]
- 比較基準モデル: [名称・量子化。未決]
- 実測tok/sの下限: [基準モデルの実測後に決める]

# 規則
1. Web取得ツールが使えるかを最初に確認する。使えない場合は「取得不能」と報告して停止する。記憶で補完しない。
2. 根拠にしてよいのは一次ソース(HFリポジトリ、LICENSE原文、公式技術レポート・論文、推論ランタイムのGitHub)のみ。解説記事・SNS・まとめは根拠にしない。
3. 候補ごとに次を埋める。取得できない項目は「未確認」と書く。
   - 重みの公開有無とURL
   - ライセンス名と、LICENSE原文に基づく商用利用可否
   - パラメータ数(MoEは総数と活性数)、量子化版の有無
   - 主要ランタイムでの対応状況(根拠のIssue・リリースURL)
   - ベンダー主張のベンチマーク値(評価設定付き)
   - 第三者による再現の有無(出典付き)
4. 各文に [事実](一次ソースURLと取得日付き)または [推論](根拠の事実を併記)のラベルを付ける。
5. [設計値] 第三者再現は、独立2ソース以上で「再現あり」、1つなら「単独ソース」とする。
6. 監視・判断対象はCPU動作に限定しない。GPU・各種アクセラレータ・音声等も含め、品質・速度・メモリ・新機能・不具合修正の価値を判断する。「要検討」は根拠に基づき追加検討する価値がある候補、「要実測」は具体的な性能や動作の確認が必要な候補とする。対象環境での採用判断は別に行う。ベンダー・投稿者の測定、独立再現、利用者の実測を区別し、ハードウェア・設定が異なる値を直接比較しない。実測未取得や特定マシンで動かないことだけを理由に対象外にしない。
7. 負の情報(回帰、ライセンス変更、取り下げ、ランタイムの不具合報告)は別枠で列挙する。
8. 出力前に、全項目の根拠URLを再度開いて原文と照合する。一致しない項目は撤回項目として理由付きで列挙する。数値は原文の表記のまま転記する。
9. 出典のない数値・仕様・主張を書かない。曖昧な推量で埋めない。該当が無ければ「該当なし」と報告する。誤りの指摘を受けた場合は、該当箇所を撤回して修正する。

# 出力形式
A. 検証済み候補 / B. ベンダー主張のみで再現がない項目 / C. 負の情報 / D. 撤回項目と未確認項目 / E. 実測が必要な候補と比較条件
```

## 10. 結果が正しいと言える客観的な基準

| 基準 | 確認方法 |
| --- | --- |
| 全項目にURLと取得日時がある | `detect.py` が機械的に出力する。URLのない項目は出ない |
| 取得できなかったソースが隠れない | 毎回の `## 0. 取得結果` に、全ソースの OK / FAIL を記録する |
| コードが仕様どおりに動く | `python3 -m unittest discover -s tests -v` の10件成功。ただしフィクスチャは合成データ |
| 検知が遅れていない | `items.jsonl` の `fetched` と `event_time` の差が、実行間隔以内 |
| 性能値の出所と条件が分かる | 投稿者の測定・独立再現・利用者の実測を区別し、ハードウェア・設定を併記する。採用比較は同一条件で行う |
| ライセンス判断が原文に基づく | `license_text_url` の LICENSE 原文を読む。タグだけでは判断しない |

## 11. 未確認事項と制約

- &#91;事実\] Hugging Face と arXiv は、あなたのWSL環境で取得できた(実行結果は17ソース中17件が OK)。
- &#91;未確認\] `GITHUB_TOKEN` を付けた場合の必要な権限と、トークンなしでの取得可否。あなたの環境では Pulls API は OK だったが、トークンを使ったかは出力から分からない。
- &#91;未確認\] Python 3.12.3 以外のバージョンでの動作。
- &#91;未確認\] WSL に割り当てられたメモリ量とコア数。
- &#91;未確認\] Ubuntuサーバーを常時稼働にできるか。
- &#91;未確認\] タスクスケジューラの設定項目名。
- 未実装: SNS・研究者アカウント・コミュニティ掲示板の監視。
- 未決: 比較基準モデル、実測tok/sの下限、判断層を実行するAI。
- 監視対象（`config.json`）は初期設定です。「影響力」そのものは測れていません。測れるのは、ダウンロード数やランタイム対応の有無などの代理指標だけで、`verify.py` が取得できるのは `downloads` までです。

## 12. 次の一手

1. §5 の手順1〜6を実施し、手順4の `## 0. 取得結果` をそのまま貼って返してください。`FAIL` の行を確認して原因を調査・修正します。
2. 基準モデルを決めてください。決まれば、WSL での llama.cpp のビルドと `llama-bench` の手順を、本書に追記します。
3. Ubuntuサーバーを常時稼働にできるか、教えてください。回答に応じて、§2 の実行環境を確定します。

## 13. 判断層の手動試行（2026-12-03追記）

ユーザー方針: 検知は実装済み。判断層をまず手動で1サイクル確認し、結果を確認した後に定期化する。§2・§9・§11の判断AI未決という記述に対し、今回はCodexで手動試行した。検知側のコード・既読状態・定期実行設定は変更していない。

### 手動実行の入口

`prompts/judge.txt` に§9のひな型を抽出し、ランタイム候補の確認項目と未確認・該当なしの扱いを補足した。次回はCodexに次のように依頼する。

```text
prompts/judge.txtを読み、reports/latest.mdの候補を手動で検証・判断してください。
最初に入力とプロンプトをreports/judgments/<新しい実行ID>/にコピーしてください。
モデル候補にはverify.pyを実行して出力を保存し、一次ソース原文と照合してください。
A〜Eの判断結果をresult.txtに、対象ID・確認日・未確認事項をmanifest.jsonに保存してください。
検知コード・既読状態・スケジュールは変更しないでください。
```

初回の保存先は `reports/judgments/2026-12-03-manual-01/`。入力のコピー、対象のJSON、使用プロンプト、実行記録、判断結果を保存した。Webで公式リリースと関連PRを開き、再度開いて照合した範囲の手動確認であり、全差分や独立再現の網羅調査は行っていない。

今回の対象はランタイム更新2件なので、HF用のverify.pyは実行不要と記録した。モデル候補の経路と実測比較は未試験。結果と出力形式をユーザーが確認し、モデル候補の手動検証も確認してから定期化する。

### 判断ジョブごとの掲載ルール

手動・定期のどちらでも、判断ジョブの実行ごとに実行フォルダへレポートを保存し、reports/README.mdを最新の結果に更新する。ルートREADME.mdは変更しない。短い結果はreports/README.mdに全文を掲載してよい。長い結果はサマリーと詳細レポートへのリンクを掲載する。どちらでも根拠と重要な未確認事項が読めるようにし、過去のレポートは検証履歴から参照できる形で残す。

候補0件でも確認日と「新着候補なし」を更新する。取得失敗・検証不能の場合はその状況を記録し、最後に成功した判断の日付とリンクを残す。GitHubへの反映にはcommit・pushが必要だが、現在は接続先未確認であり、定期化・自動反映は未設定。


## 14. 対象範囲の訂正と開発上の確認事項

2026-12-03のユーザー指示により、CPU動作への限定を撤回する。対象はCPU・GPU・各種アクセラレータのモデルと推論ランタイムで、音声等の用途も含む。i5-14400の環境は実測環境の一例であり、検知・判断の除外条件ではない。§9とprompts/judge.txtを修正済み。detect.py・verify.py・config.jsonにCPU限定の選別はなかったため、プログラム変更は不要。

初回レポートは元のプロンプトと訂正前の結果を保存し、b12937とb12927を要検討へ訂正した。これは範囲の訂正による再判定で、一次ソースの再取得ではない。「要検討」は検討価値を示し、特定環境への採用や性能優位を認定しない。

以下は公開サマリーに載せる情報ではなく、開発時に確認・解消する事項。貼付された過去ログは確認結果として再利用しない。秘密値は出力しない。

- [x] 手動ジョブでネットワーク接続を確認。収集17ソース成功、Codex CLIで19候補の一次ソース取得・検証を完了。作業環境内の制限付き実行ではCLIの状態保存が失敗し、許可された通常実行で成功した。
- [x] 判断ジョブにweb_search="live"を指定し、一次ソースの再取得を指示。実CLIの取得ログと確認日時付き結果を保存。キャッシュを含む検索結果だけで完了扱いにしない。
- [x] GitHub CLIのアカウント接続と収集時のGitHub API取得を確認。run.shはユーザーホームと配置先の.llm-watch.envを読み込む。秘密値はログ・リポジトリに含めない。
- [ ] 利用する実行環境でstate/seen.jsonが実行間に保持されることを確認する。クラウド実行は採用時に検証する。
- [ ] 比較実測を行う際に基準モデルと条件を決める。gemma3:4b・qwen3:8b (Q4_K_M) は過去ログ上の候補で、決定済みではない。GPU環境の測定をCPU環境の値として使わない。

開発上の不明点を、モデル・ランタイムの動向レポートやREADMEの結論に混ぜない。


## 15. 判断層と検証レポートの用語

**判断層で検証を行い、最新の検証レポートを作成する。** 処理の役割と成果物を次のように区別する。

| 用語 | 意味 | 使用箇所 |
| --- | --- | --- |
| 検知層 | 一次情報の新着を取得し、既存の記録との差分を抽出する処理層 | detect.py、収集処理の説明 |
| 判断層 | 候補の根拠を検証し、判定と検証レポートを作成する処理層 | システム構成、ジョブ、プロンプトの説明 |
| 検証 | 更新内容・出典・評価条件・未確認事項を確認する作業 | 処理内容の説明 |
| 判定 | 候補ごとの評価結果。要検討／要実測／保留／対象外と理由 | レポートの判定欄 |
| 検証レポート | 検証内容・判定・根拠・未確認事項・次の確認条件をまとめた成果物 | 判断層の出力 |
| 最新の検証 | 最新の検証レポートの概要と詳細リンク | reports/README.mdの見出し・ナビゲーション |
| 検証履歴 | 過去の検証レポートへの日付付きリンク一覧 | reports/README.mdの履歴欄 |

「検証」は確認した範囲を示す言葉で、独立した性能再現や採用可否の確定を意味しない。投稿者の測定・独立再現・利用者の実測は引き続き区別する。

`judge.py` は検証結果を検知日時（`fetched`）の降順に並べ、同時刻なら発生日時（`event_time`）の降順に並べる。各日時が不明な場合はその比較で末尾に置き、同順位では入力順を保つ。`--newest-first` 指定時は候補の件数を絞る前にも同じ順序を適用する。`update_readme.py` は直近の検証回の先頭3件（3件未満なら全件）をREADME冒頭に掲載する。

公開上の名称は「最新の検証」「検証履歴」に統一する。内部のreports/judgments/やprompts/judge.txtは既存パスを維持する。過去の実行時に保存したプロンプトなどの記録は書き換えない。


## 16. プログラム説明と判断層の出力の分離

ルートREADME.mdはプログラムの説明として管理し、判断ジョブの編集対象から外す。最新の検証サマリーと検証履歴はreports/README.mdに配置する。READMEからは固定リンクで検証レポートへ誘導するため、検証のたびにプログラム説明を変更する必要はない。

| 管理対象 | 編集する工程 |
| --- | --- |
| README.md、コード、設定、プロンプト、構築ドキュメント | 開発作業 |
| reports/latest.md、items.jsonl、state/seen.json | 検知層 |
| reports/README.md | 判断層。最新サマリーを更新し履歴を保持 |
| reports/judgments/新しい実行ID/ | 判断層。今回の出力を新規作成 |
| 過去の実行フォルダ | 判断ジョブでは変更しない |

判断層は、今回の詳細レポートと記録を完成させてから、reports/README.mdを更新する。再検証・訂正も新しい実行IDを使い、訂正元を参照する。検証不能の場合は失敗状況と直近の成功した検証へのリンクを掲載する。今回の分離は表示構成・出力ルールの変更であり、一次ソースの再検証や定期化は行っていない。


## 17. READMEの手動編集域と自動更新域

§16の分離を維持し、ルートREADME.mdのタイトル・概要の直下に最新の検証サマリーを表示する。プログラム説明は手動編集域、マーカーで囲んだ部分だけを自動更新域とする。§16の「READMEを変更しない」は手動編集域の保護を指し、自動更新域への専用スクリプトによる転記を認める。

- 原本: reports/README.md内のverification-summary開始・終了コメントで囲んだサマリー。
- 転記先: ルートREADME.md内の同名コメントで囲んだ部分。
- 実行: `python3 update_readme.py`。判断層がレポートを完成させた後に実行する。
- 手動編集域: タイトル、概要、構成・運用説明。Codexによる直接編集を行わない。
- マーカー欠落・重複・逆転、空サマリーはエラーで停止する。相対リンクをルート向けに変換し、ファイルを原子的に置換する。

専用スクリプトのテストで手動編集域の保持、相対リンク変換、再実行で結果が変わらないこと、不正なマーカーで停止することを確認する。今回の変更はサマリーの表示・転記であり、再検証や定期化は行わない。


## 18. 手動判断ジョブの実装

本節が現行の起動・出力仕様。過去の手動試行での「CodexがMarkdownを直接編集する」方式は、構造化結果を呼出元が検査・表示する方式に変更した。

1. ./run.shで収集する。検知の失敗終了コードは呼出元へ返す。
2. ./run_judge.sh --prepare-onlyで未検証候補の入力を確認できる。状態・公開レポートは変更しない。
3. ./run_judge.shで判断ジョブを起動する。items.jsonlからreviewed.jsonにないsource＋keyを重複除去して最大20件抽出し、今回の入力を固定する。
4. HFモデルはverify.pyの取得関数で補助情報を収集する。失敗は記録し、Codexには原文での検証を求める。
5. codex execを隔離した作業ディレクトリ・read-only・ライブWeb検索で起動する。プロンプトはprompts/judge.txt、出力仕様はschemas/judgment.schema.json。認証と外部接続が必要。
6. JSONの候補ID・判定・必須項目・根拠URL・確認日時をチェックする。CodexにコードやMarkdownの直接編集は行わせない。
7. 詳細Markdownと実行記録を保存し、サマリー・履歴とルートREADMEの自動区画をPythonで更新する。手動区画と過去レポートは保持する。
8. 成功した候補だけstate/reviewed.jsonへ記録する。全失敗時は前回の公開レポートと状態を保持し、失敗のmanifestとログを残す。

二重起動はstate/judge.lockのflockで防ぐ。Codexの実行時間上限は既定1800秒、--timeoutで変更可能。CODEX_BINで実行ファイルを指定する。--limitでバッチ件数を指定する。終了コードは0=成功または対象なし、1=失敗、2=一部失敗、3=実行中。

収集cronは6時間ごとに設定済み。GitHubへの自動反映と検証ジョブのcron登録は未設定。認証ファイル・環境変数ファイル・logs/・state/は公開しない。READMEの更新時刻と一次ソースの確認時刻は別々に記録する。


## 19. 初版の手動動作確認

2026-12-03に以下を確認した。cron登録は行っていない。

- 実Codex CLIはChatGPT認証済み。初回2件、続いて収集後の新着17件を検証し、計19件を検証済みとして記録した。
- ./run.shは17ソースすべて成功し、終了コード0。公開モデルQwen/Qwen3-0.6Bのverify.pyによる実取得も成功した。モデル経路の組み込みはフィクスチャを使った結合テストで確認したが、モデル新着を実Codexへ渡す一連の実行は未実施。
- ./run_judge.shの再実行で未検証0件となり、Codexを起動せず終了。update_readme.pyの再実行でも差分なし。
- 単体・結合テスト18件成功。失敗時の公開レポート保持、検証済み状態を進めないこと、再試行対象の保持、重複候補の除去、手動編集域の保持、根拠不足の拒否、HF補助情報の引き渡しを含む。
- READMEと検証レポートの内部リンク、開始・終了マーカー、タイトル・概要の保持を確認した。
- .gitignoreで環境変数ファイル、認証用ディレクトリ、logs/、state/、キャッシュを除外。初版はコード・プロンプト・スキーマ・テスト・説明・完成した検証レポートだけを選択してコミットする。

リポジトリはhttps://github.com/takaodan/llm-watch（public）。この作業環境では既存.git領域が書き込み対象外のため、初版作成用のGitメタデータを/tmpに置いてコミットとpushを行う。通常の開発環境ではリモートをcloneして利用する。

残作業はcron登録、GitHubへの自動反映、保留候補・既存PRの状態変化の継続追跡。これらは初版の手動フローに含めない。実測を行う場合の比較モデルとハードウェアは候補ごとに決定する。


## 20. 検証バックエンド差し替えと日次 cron 運用（2026-12-16 更新）

初版では Codex CLI 固定・手動実行・手動 push としていた判断層を、以下のように拡張した。

### 20.1 検証バックエンドの差し替え対応

`judge.py` のモデル呼び出しを `llm_watch/backends.py` の `BACKEND_RUNNERS` に集約し、以下の 3 系統を差し替えて運用できるようにした。

- `agy`（Antigravity CLI、`--output-format json` + `--json-schema` で `structured_output` を取得。`~/.gemini/bin/agy` を自動検出）
- `gemini`（Gemini CLI、`--skip-trust --output-format json` で `response` から JSON を抽出）
- `codex`（Codex CLI、従来の `codex exec --sandbox read-only --output-schema`）

バックエンドおよびモデルの解決優先順位は次のとおり。

- バックエンド: `--backend` 引数 > 環境変数 `LLM_WATCH_JUDGE_BACKEND` > `config.json` の `judge_backend`（現在 `agy`） > `codex`
- モデル: `--model` 引数 > 環境変数 `AGY_MODEL` / `GEMINI_MODEL` / `CODEX_MODEL` > `config.json` の `judge_models` 内の該当バックエンド > CLI 既定
- バイナリ: 環境変数 `AGY_BIN` / `GEMINI_BIN` / `CODEX_BIN` > `PATH`（`agy` は `~/.gemini/bin/agy` へフォールバック）
- 実行記録 `manifest.json` には使用した `backend`（指定時は `model`）を記録し、後続の比較・追跡ができるようにした。

### 20.2 日次 cron 実行とレポート成果物のみの自動 push

- [日次検証の最新結果と履歴](https://github.com/takaodan/llm-watch/blob/reports/reports/README.md) は `reports` ブランチで公開する。main の README に掲載する結果は保存時点の例とする。
- 毎日 JST 10:30（`30 10 * * *`）に `run_judge_cron.sh` を実行する。agy の `gemini-helium-low` で直近24時間の未検証候補を新しい順に最大5件検証する。
- `state/reports-worktree` を同期し、成功または一部成功した実行の詳細と検証索引だけを公開する。手動実行で更新するローカルの README と検知用の `reports/latest.md` は自動公開しない。
- ログは `logs/judge.log` に追記する。未送信分は `./run_judge_cron.sh --publish-only` で再送できる。ロック競合は終了コード3、手動復旧が必要な公開競合は終了コード4で停止する。詳細は [公開の監視と復旧](README.md#公開の監視と復旧) を参照する。

### 20.3 動作確認

- 2026-12-16 に `agy` バックエンドで `--limit 3` の実機検証を実施し、3/3 件すべて `complete`（`2026-12-16T181730+0900-bbdd5775`）でレポート・`README.md`・`state/reviewed.json` の更新と GitHub へのレポート反映を確認した。
