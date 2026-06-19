import json
from pathlib import Path

from openai import OpenAI

client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


def get_file_content(path: str) -> dict:
    file_path = Path(path)

    if not file_path.exists():
        return {
            "success": False,
            "error": f"文件不存在: {path}"
        }

    content = file_path.read_text(encoding="utf-8")

    return {
        "success": True,
        "path": str(file_path),
        "content": content
    }


tools = [
    {
        "type": "function",
        "function": {
            "name": "get_file_content",
            "description": "读取本地文件内容",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "要读取的文件路径"
                    }
                },
                "required": ["path"]
            }
        }
    }
]

messages = [
    {
        "role": "user",
        "content": "请读取 Demo5.py 文件，并总结它的作用"
    }
]

print("第一步：请求大模型，让它判断是否需要调用工具...")

response = client.chat.completions.create(
    model="qwen-plus",
    messages=messages,
    tools=tools
)

message = response.choices[0].message

print("第二步：大模型返回结果：")
print(message)

if not message.tool_calls:
    print("大模型没有调用工具，直接回复：")
    print(message.content)
    exit()

tool_call = message.tool_calls[0]

print("第三步：大模型决定调用工具：")
print(tool_call.function.name)
print(tool_call.function.arguments)

args = json.loads(tool_call.function.arguments)

print("第四步：Python 执行本地函数...")
tool_result = get_file_content(args["path"])

print("第五步：工具执行结果：")
print(tool_result)

messages.append(message)
messages.append({
    "role": "tool",
    "tool_call_id": tool_call.id,
    "content": json.dumps(tool_result, ensure_ascii=False)
})

print("第六步：把工具结果发回给大模型，让它总结...")

final_response = client.chat.completions.create(
    model="qwen-plus",
    messages=messages,
    tools=tools
)

print("最终结果：")
print(final_response.choices[0].message.content)
