import requests
from src.config import API_URL, HEADERS, MODEL_NAME, REQUEST_TIMEOUT, TEMPERATURE

def call_ai_api(messages: list) -> tuple[bool, str]:
    """单次API调用，无自动重试，减少等待时长"""
    payload = {
        "model": MODEL_NAME,
        "temperature": TEMPERATURE,
        "messages": messages
    }
    try:
        resp = requests.post(
            url=API_URL,
            headers=HEADERS,
            json=payload,
            timeout=REQUEST_TIMEOUT
        )
        # 密钥失效
        if resp.status_code == 401:
            return False, "API密钥失效，请重新配置密钥"
        # 接口异常
        if resp.status_code != 200:
            return False, f"接口请求异常，状态码{resp.status_code}"
        # 解析返回内容
        res_json = resp.json()
        reply = res_json["choices"][0]["message"]["content"]
        return True, reply

    except requests.exceptions.Timeout:
        return False, "AI响应超时，请稍后再试"
    except requests.exceptions.ConnectionError:
        return False, "网络连接失败，请检查网络/关闭代理VPN"
    except (KeyError, IndexError):
        return False, "AI返回数据格式异常，请重新提问"
    except Exception as err:
        return False, f"未知错误：{str(err)}"