import os

STUDENT_ID = os.environ.get("StuId", "")
PASSWORD = os.environ.get("UISPsw", "")
# UIS requires a TOTP second factor since 2026-11-09. Base32 secret from the
# UIS account-security binding page (repository secret UIS_TOTP_SECRET).
TOTP_SECRET = os.environ.get("UIS_TOTP_SECRET", "").strip()

WEBVPN_BASE = "https://webvpn.fudan.edu.cn"
IDP_BASE = "https://id.fudan.edu.cn"
ICOURSE_BASE = "https://icourse.fudan.edu.cn"

WEBVPN_AES_KEY = b"wrdvpnisthebest!"
WEBVPN_AES_IV = b"wrdvpnisthebest!"

TENANT_CODE = "222"
GROUP_CODE = "2095000001"

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)

# LLM (ModelScope OpenAI-compatible API)
DASHSCOPE_API_KEY = os.environ.get("DASHSCOPE_API_KEY", "")
LLM_BASE_URL = "https://api-inference.modelscope.cn/v1/"
# ModelScope occasionally removes the inference provider behind an individual
# model ID (HTTP 400 "has no provider supported"), so keep several fallbacks.
# They are tried in order. Override the list without a code change by setting
# the LLM_MODELS repository variable / env var (comma-separated).
_DEFAULT_LLM_MODELS = [
    "Qwen/Qwen3.8-27B",
    "deepseek-ai/DeepSeek-V4.1-Flash",
    "Qwen/Qwen3.8-Flash-Next",
    "ZhipuAI/GLM-5.2",
    "moonshotai/Kimi-K3.1-Pro",
    "Qwen/Qwen3.5-397B-A17B",  # kept as last resort in case its provider returns
]
LLM_MODELS = [
    m.strip()
    for m in (
        os.environ.get("LLM_MODELS") or ",".join(_DEFAULT_LLM_MODELS)
    ).split(",")
    if m.strip()
]

# Gemini fallback (for content policy bypass)
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
GEMINI_MODELS = [
    "gemini-2.5-flash",
    "gemini-3-flash-preview"
]

# QQ SMTP
SMTP_EMAIL = os.environ.get("SMTP_EMAIL", "")
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD", "")
RECEIVER_EMAIL = os.environ.get("RECEIVER_EMAIL", "")
SMTP_HOST = "smtp.qq.com"
SMTP_PORT = 465

# Database & Storage
DATA_DIR = os.environ.get("DATA_DIR", "data")
VIDEO_DIR = os.path.join(DATA_DIR, "videos")
DB_PATH = os.environ.get("DB_PATH", os.path.join(DATA_DIR, "icourse.db"))

# SenseVoice STT (sherpa-onnx)
SENSEVOICE_MODEL_DIR = os.environ.get(
    "SENSEVOICE_MODEL_DIR",
    "sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17",
)
SILERO_VAD_PATH = os.environ.get("SILERO_VAD_PATH", "silero_vad.onnx")

# 监控的课程 ID 列表
COURSE_IDS = [
    c.strip()
    for c in os.environ.get("COURSE_IDS", "").split(",")
    if c.strip()
]
