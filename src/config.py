import os
from dotenv import load_dotenv
from pathlib import Path

# 加载项目根目录.env配置文件
env_file = Path(__file__).parent.parent / ".env"
load_dotenv(env_file)

# API基础配置
API_URL = os.getenv("API_URL", "https://api.siliconflow.cn/v1/chat/completions")
SILICONFLOW_API_KEY = os.getenv("SILICONFLOW_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "Qwen/Qwen2.5-3B-Instruct")

# 请求参数优化
REQUEST_TIMEOUT = 45
TEMPERATURE = 0.1

# 请求头
HEADERS = {
    "Authorization": f"Bearer {SILICONFLOW_API_KEY}",
    "Content-Type": "application/json"
}