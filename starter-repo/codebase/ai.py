"""Nối model — chỗ DUY NHẤT trong bản chạy thử gọi model AI.

Hợp đồng (giữ nguyên để khung đo được token):
    call_model(system: str, user: str) -> dict với 4 khoá:
        "text":       str   chữ model trả về
        "model":      str   tên model đã gọi (để tra giá ở bảng giá model)
        "tokens_in":  int   số token vào, lấy từ usage của API — KHÔNG ước lượng
        "tokens_out": int   số token ra, lấy từ usage của API — KHÔNG ước lượng

Hỗ trợ các provider qua thư viện chuẩn Python (urllib):
    MODEL_PROVIDER = fake | openai | deepseek | anthropic | gemini | ollama
Cấu hình trong file `.env` (xem docs/connect-model.md). Không commit `.env`.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request

from tracing import model_call

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_env(path=os.path.join(ROOT, ".env")):
    """Đọc file .env (KEY=VALUE mỗi dòng) vào biến môi trường, không ghi đè biến đã có."""
    if not os.path.exists(path):
        return
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()
MODEL_PROVIDER = (os.environ.get("MODEL_PROVIDER") or "fake").strip().lower()
MODEL_NAME = (os.environ.get("MODEL_NAME") or "").strip()
API_KEY = (os.environ.get("API_KEY") or "").strip()
API_BASE_URL = (os.environ.get("API_BASE_URL") or "").strip()
SHOW_RAW = False

URL_OPENAI = "https://api.openai.com/v1/chat/completions"
URL_DEEPSEEK = "https://api.deepseek.com/chat/completions"
URL_CLAUDE = "https://api.anthropic.com/v1/messages"
URL_OLLAMA = "http://localhost:11434/api/chat"


def post_json(url: str, headers: dict, body: dict, timeout: int = 60) -> dict:
    """Gửi POST JSON bằng thư viện chuẩn (urllib), trả về dict JSON phản hồi."""
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        method="POST",
        headers=dict({"Content-Type": "application/json"}, **headers),
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        raise RuntimeError("HTTP %d: %s" % (e.code, detail))
    if SHOW_RAW:
        print(json.dumps(data, ensure_ascii=False, indent=2)[:3000])
    return data


def _call_openai_compat(url: str, system: str, user: str) -> dict:
    messages = ([{"role": "system", "content": system}] if system else []) + [
        {"role": "user", "content": user}
    ]
    body = {"model": MODEL_NAME, "messages": messages, "temperature": 0}
    data = post_json(url, {"Authorization": "Bearer " + API_KEY}, body)
    usage = data.get("usage") or {}
    return {
        "text": data["choices"][0]["message"]["content"] or "",
        "tokens_in": int(usage.get("prompt_tokens", 0)),
        "tokens_out": int(usage.get("completion_tokens", 0)),
    }


def call_openai(system: str, user: str) -> dict:
    return _call_openai_compat(API_BASE_URL or URL_OPENAI, system, user)


def call_deepseek(system: str, user: str) -> dict:
    return _call_openai_compat(API_BASE_URL or URL_DEEPSEEK, system, user)


def call_claude(system: str, user: str) -> dict:
    body = {
        "model": MODEL_NAME,
        "max_tokens": 512,
        "temperature": 0,
        "system": system or "",
        "messages": [{"role": "user", "content": user}],
    }
    headers = {"x-api-key": API_KEY, "anthropic-version": "2023-06-01"}
    data = post_json(API_BASE_URL or URL_CLAUDE, headers, body)
    text = "".join(
        b.get("text", "") for b in data.get("content", []) if b.get("type") == "text"
    )
    usage = data.get("usage") or {}
    return {
        "text": text,
        "tokens_in": int(usage.get("input_tokens", 0)),
        "tokens_out": int(usage.get("output_tokens", 0)),
    }


def call_gemini(system: str, user: str) -> dict:
    base = (API_BASE_URL or "https://generativelanguage.googleapis.com/v1beta").rstrip("/")
    url = "%s/models/%s:generateContent?key=%s" % (
        base,
        urllib.parse.quote(MODEL_NAME, safe=""),
        urllib.parse.quote(API_KEY, safe=""),
    )
    body = {
        "contents": [{"role": "user", "parts": [{"text": user}]}],
        "generationConfig": {"temperature": 0, "responseMimeType": "application/json"},
    }
    if system:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    data = post_json(url, {}, body)
    candidates = data.get("candidates") or []
    parts = (candidates[0].get("content", {}).get("parts") or []) if candidates else []
    text = "".join(p.get("text", "") for p in parts if isinstance(p, dict))
    usage = data.get("usageMetadata") or {}
    tokens_in = int(usage.get("promptTokenCount", 0))
    tokens_out = int(usage.get("candidatesTokenCount", 0)) + int(usage.get("thoughtsTokenCount", 0))
    return {"text": text, "tokens_in": tokens_in, "tokens_out": tokens_out}


def call_ollama(system: str, user: str) -> dict:
    messages = ([{"role": "system", "content": system}] if system else []) + [
        {"role": "user", "content": user}
    ]
    body = {"model": MODEL_NAME, "messages": messages, "stream": False}
    data = post_json(API_BASE_URL or URL_OLLAMA, {}, body, timeout=300)
    return {
        "text": (data.get("message") or {}).get("content", ""),
        "tokens_in": int(data.get("prompt_eval_count", 0)),
        "tokens_out": int(data.get("eval_count", 0)),
    }


@model_call
def call_model(system: str, user: str) -> dict:
    if MODEL_PROVIDER == "fake":
        last = (user.strip().splitlines() or [""])[-1]
        return {
            "text": "[câu trả lời giả — chưa nối model] " + last[:60],
            "model": "fake",
            "tokens_in": 0,
            "tokens_out": 0,
        }
    if MODEL_PROVIDER == "openai":
        r = call_openai(system, user)
    elif MODEL_PROVIDER == "deepseek":
        r = call_deepseek(system, user)
    elif MODEL_PROVIDER in ("anthropic", "claude"):
        r = call_claude(system, user)
    elif MODEL_PROVIDER == "gemini":
        r = call_gemini(system, user)
    elif MODEL_PROVIDER == "ollama":
        r = call_ollama(system, user)
    else:
        raise NotImplementedError(
            "MODEL_PROVIDER=%s chưa được hỗ trợ trong codebase/ai.py (hỗ trợ: openai, deepseek, anthropic, gemini, ollama)."
            % MODEL_PROVIDER
        )
    return {
        "text": r["text"],
        "model": MODEL_NAME,
        "tokens_in": int(r["tokens_in"]),
        "tokens_out": int(r["tokens_out"]),
    }
