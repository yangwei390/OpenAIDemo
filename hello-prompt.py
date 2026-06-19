import json
from pathlib import Path

from openai import OpenAI

client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


# file_path = input("请输出代码文件路径：")
def get_weather(city: str) -> str:
    if "北京" in city:
        return "28摄氏度"
    elif "上海" in city:
        return "32摄氏度"
    else:
        return "无法查询"


def get_file_content(path: str) -> dict:
    """
    读取指定文件内容
    :param path:
    :return:
    """
    print("此方法被调用了")
    filt_path = Path(path)
    if not filt_path.exists():
        return {
            "success": False,
            "error": "文件不存在"
        }
    if not filt_path.is_file():
        return {
            "success": False,
            "error": "路径不是文件"
        }
    content = filt_path.read_text(encoding="utf-8")
    return {
        "success": True,
        "path": str(filt_path),
        "content": content
    }


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_file_content",
            "description": "读取指定文件内容",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "文件路径"
                    }
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "获取城市气温",
            "parameters": {
                "type": "string",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "城市名称"
                    }
                },
                "required": ["city"]
            }
        }
    }
]


def get_completions_for_prompt(prompt):
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model="qwen-plus",
        messages=messages,
        tools=tools,
        # temperature=0,
    )
    print("1111111 用户输入内容，调用模型")
    msg = response.choices[0].message
    if not msg.tool_calls:
        print("222222 大模型不准备调用工具，直接返回结果")
        return msg.content
    tool_call = msg.tool_calls[0]
    print("333333 大模型决定调用工具")
    args = json.loads(tool_call.function.arguments)
    print("4444444 执行本地函数")
    tool_result = None
    if "get_weather" == tool_call.function.name:
        tool_result = get_weather(args["city"])
    elif "get_file_content" == tool_call.function.name:
        tool_result = get_file_content(args["path"])
    print(f"55555 工具执行结果 {tool_result}")
    messages.append(msg)
    messages.append({
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": json.dumps(tool_result, ensure_ascii=False)
    })
    print(f"6666666 把工具结果发回给大模型，让他总结，结果是：{messages}")
    final_response = client.chat.completions.create(
        model="qwen-plus",
        messages=messages,
        tools=tools,
    )
    return final_response.choices[0].message.content


# prompt = "读取 Demo5.py 文件"
prompt = "今天天气怎么样"
response = get_completions_for_prompt(prompt)
print(response)
