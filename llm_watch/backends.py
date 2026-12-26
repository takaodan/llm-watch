"""検証CLIの選択、モデル設定、各CLI固有の応答処理。"""
import json
import os
import re
from pathlib import Path
import shutil
import subprocess


def extract_json_object(text):
    """Markdownのコードフェンスを含む応答からJSONオブジェクトを取り出す。"""
    cleaned = text.strip()
    if cleaned.startswith('```'):
        cleaned = re.sub(r'^```(?:json)?\s*\n?', '', cleaned)
        cleaned = re.sub(r'\n?```\s*$', '', cleaned).strip()
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        start, end = cleaned.find('{'), cleaned.rfind('}')
        if start == -1 or end <= start:
            raise ValueError('JSON object not found in model output')
        data = json.loads(cleaned[start:end + 1])
    if not isinstance(data, dict):
        raise ValueError('model output JSON must be an object')
    return data


def invoke_codex(binary, work, schema, instruction, log_file, timeout, model=None):
    result_path = work / 'result.json'
    command = [binary, 'exec', '--ephemeral', '--skip-git-repo-check', '--sandbox', 'read-only',
               '-c', 'web_search="live"', '-C', str(work), '--output-schema', str(schema),
               '-o', str(result_path)]
    if model:
        command += ['-m', model]
    command.append('-')
    done = subprocess.run(command, input=instruction, encoding='utf-8', stdout=log_file, stderr=log_file, timeout=timeout)
    if done.returncode:
        raise RuntimeError(f'Codex exit {done.returncode}')
    return json.loads(result_path.read_text(encoding='utf-8'))


def invoke_gemini(binary, work, schema, instruction, log_file, timeout, model=None):
    schema_text = schema.read_text(encoding='utf-8')
    gemini_instruction = (
        instruction
        + '\n\n# 出力JSONスキーマ（厳守）\n'
        + 'Markdownのコードブロックや前置き・後書きを付けず、以下のJSON Schemaに厳密準拠したJSONオブジェクト単体だけを出力すること。\n'
        + schema_text
    )
    approval_mode = os.environ.get('GEMINI_APPROVAL_MODE', 'yolo')
    command = [binary, '--skip-trust', '--output-format', 'json', '--approval-mode', approval_mode,
               '-p', '標準入力の指示に従い、作業ディレクトリのinput.jsonとverify.jsonlを検証し、指定JSONスキーマ単体のみを出力してください。']
    if model:
        command += ['-m', model]
    done = subprocess.run(command, input=gemini_instruction, encoding='utf-8', cwd=str(work),
                          stdout=subprocess.PIPE, stderr=log_file, timeout=timeout)
    if done.stdout:
        log_file.write(done.stdout + '\n')
    if done.returncode:
        raise RuntimeError(f'Gemini CLI exit {done.returncode}')
    envelope = json.loads(done.stdout)
    if envelope.get('error'):
        raise RuntimeError(f"Gemini CLI error: {envelope['error']}")
    response_text = envelope.get('response')
    if not isinstance(response_text, str) or not response_text.strip():
        raise RuntimeError('Gemini CLI returned empty response')
    return extract_json_object(response_text)


def invoke_agy(binary, work, schema, instruction, log_file, timeout, model=None):
    mode = os.environ.get('AGY_MODE', 'auto')
    command = [binary, '--output-format', 'json', '--json-schema', str(schema),
               '--disable-slash-commands', '--mode', mode, '--dangerously-skip-permissions']
    if model:
        command += ['--model', model]
    command += ['--print', instruction]
    done = subprocess.run(command, encoding='utf-8', cwd=str(work),
                          stdout=subprocess.PIPE, stderr=log_file, timeout=timeout)
    if done.stdout:
        log_file.write(done.stdout + '\n')
    if done.returncode:
        raise RuntimeError(f'Antigravity CLI exit {done.returncode}')
    envelope = json.loads(done.stdout)
    if envelope.get('is_error') or envelope.get('error'):
        raise RuntimeError(f"Antigravity CLI error: {envelope.get('error') or envelope.get('result')}")
    structured = envelope.get('structured_output')
    if isinstance(structured, dict):
        return structured
    for key in ('result', 'response'):
        val = envelope.get(key)
        if isinstance(val, dict):
            return val
        if isinstance(val, str) and val.strip():
            return extract_json_object(val)
    raise RuntimeError('Antigravity CLI returned empty response')


BACKEND_RUNNERS = {
    'codex': invoke_codex,
    'gemini': invoke_gemini,
    'agy': invoke_agy,
}


BACKENDS = tuple(BACKEND_RUNNERS)


def resolve_backend(cli_backend, config=None):
    cfg = config or {}
    return cli_backend or os.environ.get('LLM_WATCH_JUDGE_BACKEND') or cfg.get('judge_backend') or 'codex'


BACKEND_BIN_ENVS = {
    'codex': 'CODEX_BIN',
    'gemini': 'GEMINI_BIN',
    'agy': 'AGY_BIN',
}
BACKEND_MODEL_ENVS = {
    'codex': 'CODEX_MODEL',
    'gemini': 'GEMINI_MODEL',
    'agy': 'AGY_MODEL',
}


def resolve_backend_binary(backend):
    env_key = BACKEND_BIN_ENVS[backend]
    found = os.environ.get(env_key) or shutil.which(backend)
    if found:
        return found
    if backend == 'agy':
        fallback = Path.home() / '.gemini' / 'bin' / 'agy'
        if fallback.is_file():
            return str(fallback)
    return None


def resolve_model(backend, cli_model, config=None):
    if cli_model:
        return cli_model
    env_key = BACKEND_MODEL_ENVS[backend]
    if os.environ.get(env_key):
        return os.environ[env_key]
    cfg = config or {}
    models = cfg.get('judge_models', {})
    if backend in models:
        return models[backend] or None
    # 旧設定はその設定ファイルの既定バックエンドだけに適用
    if backend == (cfg.get('judge_backend') or 'codex'):
        return cfg.get('judge_model') or None
    return None
