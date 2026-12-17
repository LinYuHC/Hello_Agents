from openai import OpenAI, APITimeoutError, APIConnectionError
from app.core.config import settings
from app.clients.exceptions import LLMTimeoutError, LLMConnectionError

client = OpenAI(
    api_key=settings.API_KEY,
    base_url=settings.BASE_URL,
    timeout=30
)



# 创建ai客户端初始化
def generate(prompt:str,system_prompt:str=None)-> str:
    """
    模型调用
    :param system_prompt:
    :param prompt: 用户输入
    :return: ai输出
    """
    messages = []

    if system_prompt:
        messages.append({
            "role":"system",
            "content":system_prompt
        })
    messages.append({
        "role":"user",
        "content":prompt
    })

    try:
        response = client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=messages
        )
    except APITimeoutError as e:
        raise LLMTimeoutError("模型请求超时") from e
    except APIConnectionError as e:
        raise LLMConnectionError("模型服务连接失败") from e

    # 外层基础判断
    if not response:
        raise ValueError("Response is NULL!")
    # 1.先确保有Key
    try:
        content = response.choices[0].message.content
    except (AttributeError,KeyError,IndexError,TypeError) as e:
        raise ValueError(f"响应结构不符合预期，获取数据失败{type(e).__name__}-{e}") from e

    # 2.再确保有Value
    if not content or not content.strip():
        raise ValueError("模型没有返回有效内容（为空或纯空白）")
    return content
