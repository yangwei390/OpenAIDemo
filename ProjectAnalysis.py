import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

workflow_state = {}
workflow_artifacts = {}


# 获取路径下Android项目的基本文件
def list_files(path: str):
    result = []
    root = Path(path)
    for file in root.rglob("*"):
        if file.is_file():
            suffix = file.suffix
            if suffix in [".kt", ".java", ".xml", ".gradle"]:
                result.append(str(file))
    return {
        "count": len(result),
        "files": result
    }


# print(list_files("/Users/yangwei/AndroidWork/MyMVVM"))


# 读取指定文件内容
def get_file_content(path: str):
    file_path = Path(path)
    if not file_path.exists():
        return {
            "success": False,
            "error": f"文件不存在: {path}"
        }
    if not file_path.is_file():
        return {
            "success": False,
            "error": f"不是文件: {path}"
        }
    try:
        content = file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        content = file_path.read_text(encoding="gbk")
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
    lines = content.splitlines()
    return {
        "success": True,
        "path": str(file_path),
        "file_name": file_path.name,
        "suffix": file_path.suffix,
        "line_count": len(lines),
        "content": content
    }


# print(get_file_content("/Users/yangwei/AndroidWork/MyMVVM/app/src/main/AndroidManifest.xml"))


# 根据关键字搜索匹配文件
def search_keyword(path: str, keyword: str):
    result = []
    root = Path(path)

    allowed_suffix = {".kt", ".java", ".xml", ".gradle", ".md", ".json"}
    ignore_dirs = {".git", ".idea", ".gradle", "build", "node_modules"}

    for file in root.rglob("*"):
        if not file.is_file():
            continue

        if file.suffix not in allowed_suffix:
            continue

        if any(part in ignore_dirs for part in file.parts):
            continue

        try:
            lines = file.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            try:
                lines = file.read_text(encoding="gbk").splitlines()
            except Exception:
                continue
        except Exception:
            continue

        matches = []

        for index, line in enumerate(lines, start=1):
            if keyword in line:
                matches.append({
                    "line": index,
                    "content": line.strip()
                })

        if matches:
            result.append({
                "file_name": file.name,
                "full_path": str(file),
                "total_lines": len(lines),
                "matches": matches[:5]
            })

    return {
        "count": len(result),
        "result": result[:50]
    }
    # result = []
    # root = Path(path)
    # # rglob 递归匹配所有文件
    # for file in root.rglob("*"):
    #     if file.is_file():
    #         has_keyword = False
    #         line_count = 0
    #         with open(file, "r", encoding="utf-8") as f:
    #             for line in f:
    #                 line_count += 1
    #                 if keyword in line:
    #                     has_keyword = True
    #         if has_keyword:
    #             result.append({"file": file.name, "lines": line_count})
    # return {"result": result}


# print(search_keyword("/Users/yangwei/AndroidWork/MyMVVM", "ViewModel"))


# 保存分析报告到本地
def save_report(path: str, content: str):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


# result = list_files("/Users/yangwei/AndroidWork/WelcomeComponent")
# result = get_file_content("/Users/yangwei/AndroidWork/WelcomeComponent/app/src/main/AndroidManifest.xml")
# result = search_keyword("/Users/yangwei/AndroidWork/WelcomeComponent/app","build")
# save_report("/Volumes/拓展SSD/Mac/PythonWrok/OpenAIDemo/myReport.md", "这是我第一个报告")
# print(result)

tools = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "列出指定 Android 项目目录下的关键源码文件，包括 kt、java、xml、gradle 文件",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Android 项目的根目录路径"
                    }
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_file_content",
            "description": "读取指定文件的完整内容",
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
    },
    {
        "type": "function",
        "function": {
            "name": "search_keyword",
            "description": "在指定目录下搜索文件内容中包含关键字的位置，返回命中文件、行号、匹配内容。不要用它读取完整文件内容；如需完整内容，请再调用 get_file_content。",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "要搜索的目录路径"
                    },
                    "keyword": {
                        "type": "string",
                        "description": "要搜索的关键字"
                    }
                },
                "required": ["path", "keyword"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "save_report",
            "description": "把分析报告保存到本地 Markdown 文件",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "报告保存路径，例如 /xxx/project_report.md"
                    },
                    "content": {
                        "type": "string",
                        "description": "要保存的报告内容"
                    }
                },
                "required": ["path", "content"]
            }
        }
    }
]

TOOLS_MAP = {
    "list_files": list_files,
    "get_file_content": get_file_content,
    "search_keyword": search_keyword,
    "save_report": save_report,
}


def execute_tool(tool_call):
    tool_name = tool_call.function.name
    args = json.loads(tool_call.function.arguments)
    print(f"\n准备调用工具: {tool_name}")
    print(f"参数: {args}")
    if tool_name not in TOOLS_MAP:
        return {
            "success": False,
            "error": f"未知工具: {tool_name}"
        }
    try:
        tool_func = TOOLS_MAP[tool_name]
        full_result = tool_func(**args)
        if full_result is None:
            full_result = {
                "success": True,
                "message": f"{tool_name} 执行成功"
            }
        model_result = build_model_result(tool_name, args, full_result)
        return model_result

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


def build_model_result(tool_name, args, full_result):
    if tool_name == "list_files":
        workflow_state["files_count"] = full_result["count"]
        workflow_artifacts["files"] = full_result["files"]
        return {
            "success": True,
            "count": full_result["count"],
            "sample_files": full_result["files"][:30],
            "note": "完整文件列表已保存到本地 artifacts。"
        }
    if tool_name == "get_file_content":
        if not full_result.get("success"):
            return full_result

        file_path = full_result["path"]
        content = full_result["content"]
        workflow_state.setdefault("read_files", []).append({
            "path": file_path,
            "file_name": full_result["file_name"],
            "line_count": full_result["line_count"]})
        workflow_artifacts[f"file:{file_path}"] = full_result
        return {
            "success": True,
            "path": file_path,
            "file_name": full_result["file_name"],
            "line_count": full_result["line_count"],
            "content_preview": content[:500],
            "note": "完整文件内容已保存到本地 artifacts。"
        }
    if tool_name == "search_keyword":
        keyword = args["keyword"]
        results = full_result.get("result", [])

        workflow_state[f"{keyword}_count"] = full_result.get("count", len(results))
        workflow_artifacts[f"{keyword}_detail"] = full_result

        return {
            "success": True,
            "keyword": keyword,
            "count": len(results),
            "top_results": results[:15],
            "note": "完整搜索结果已保存到本地 artifacts。"
        }
    return full_result


def make_plan(task: str):
    messages = [
        {
            "role": "system",
            "content": """
    你是一个 Android 项目分析 Planner。
    你只负责制定执行计划。
    必须返回合法 JSON。
    不要返回 Markdown。
    不要返回解释文字。
    不要使用 ```json 代码块。
    不要包含打开 Android Studio、运行项目、人工浏览等无法通过工具完成的步骤。
    JSON 格式如下：
    {
        "steps": [
            {
                "id": 1,
                "type": "scan",
                "task": "扫描项目结构"
            },
          {
               "id": 2,
               "type": "analyze",
               "task": "分析 ViewModel 和 Repository"
            },
            {
                "id": 3,
                "type": "report",
                "task": "生成最终报告"
            }
            ....
        ]
    }
    """
        },
        {
            "role": "user",
            "content": f"请为这个任务生成 JSON 执行计划：{task}"
        }
    ]
    response = client.chat.completions.create(
        model="qwen-max",
        messages=messages,
        response_format={
            "type": "json_object"
        }
    )
    return response.choices[0].message.content


def analysis_from_llm(prompt: str):
    messages = [
        {
            "role": "system",
            "content": "你是一个 Android 项目分析助手。你可以通过工具查看目录、读取文件、搜索关键字，并在需要时保存报告。"
        },
        {
            "role": "user",
            "content": prompt
        }
    ]
    called_tools = set()
    max_rounds = 8
    for round_index in range(max_rounds):
        response = client.chat.completions.create(
            model="qwen-max",
            messages=messages,
            tools=tools,
        )
        message = response.choices[0].message

        if not message.tool_calls:
            print("\n最终回答：")
            print(message.content)
            return message.content
        messages.append(message)

        for tool_call in message.tool_calls:
            tool_key = (tool_call.function.name, tool_call.function.arguments)
            if tool_key in called_tools:
                tool_result = {
                    "success": False,
                    "error": "这个工具和参数已经调用过，请不要重复调用，请基于已有结果继续分析。"
                }
            else:
                called_tools.add(tool_key)
                tool_result = execute_tool(tool_call)
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(tool_result, ensure_ascii=False)
            })
    summary_prompt = {
        "role": "user",
        "content": "工具调用次数已达到上限。请基于目前已获得的信息，直接输出项目分析总结，不要再调用工具。"
    }
    messages.append(summary_prompt)
    final_response = client.chat.completions.create(
        model="qwen-max",
        messages=messages
    )
    print(final_response.choices[0].message.content)
    return final_response.choices[0].message.content


user_task = input("请输入您的任务")
plan = json.loads(make_plan(user_task))
print(f"大模型拆解任务后的计划是：{plan}")
# steps = plan["steps"]
# for step in steps:
#     print(f"当前的操作是{step}")
#     # for step in plan:
#     isReport = "report" in step or "报告" in step
#     execute_prompt = f"""
#     任务：
#     {user_task}
#     执行计划：
#     {step}
#     请按照计划进行，
#     需要时调用工具。
#     当前项目状态：
#     {workflow_state}
#     {"" if not isReport else f"所有项目状态：{workflow_artifacts}"}
#     继续分析
#     """
#     print(execute_prompt)
#     analysis_from_llm(execute_prompt)

# def analyze_project_workflow(project_path: str):
#     print("\n===== 阶段1：扫描项目结构 =====")
#     structure = analysis_from_llm(f"""
# 只做阶段1：扫描项目结构。
# 项目路径：{project_path}
#
# 要求：
# 1. 使用 list_files 查看项目文件
# 2. 总结项目目录结构
# 3. 不要读取大量源码
# 4. 不要保存报告
# """)
#
#     print("\n===== 阶段2：分析配置文件 =====")
#     config = analysis_from_llm(f"""
# 只做阶段2：分析配置文件。
# 项目路径：{project_path}
#
# 重点分析：
# 1. settings.gradle
# 2. build.gradle
# 3. AndroidManifest.xml
#
# 请使用 search_keyword 和 get_file_content。
# 不要分析业务代码。
# """)
#
#     print("\n===== 阶段3：统计核心组件 =====")
#     components = analysis_from_llm(f"""
# 只做阶段3：统计核心组件。
# 项目路径：{project_path}
#
# 请搜索并统计：
# 1. Activity
# 2. Fragment
# 3. ViewModel
# 4. Repository
#
# 只返回统计结果和关键文件路径。
# """)
#
#     print("\n===== 阶段4：生成最终报告 =====")
#     final_report = analysis_from_llm(f"""
# 请根据以下阶段结果，生成 Android 项目分析报告。
#
# 项目结构：
# {structure}
#
# 配置分析：
# {config}
#
# 核心组件：
# {components}
#
# 输出 Markdown 格式。
# """)
#
#     return final_report

# user_task = input("请输入您的任务")
# print(analyze_project_workflow(user_task))
