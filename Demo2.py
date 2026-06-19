from openai import OpenAI

client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


def get_completions_for_prompt(prompt, model="qwen-plus"):
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,
    )
    return response.choices[0].message.content


# prompt = """请生成包括书名、作者和类别的三本虚拟书籍清单，\
# 直接以JSON格式提供，其中包含以下键：book_id,title,author,gener"""
# response = get_completions_for_prompt(prompt)
# print(response)

# 有步骤的文本
text_1 = f"""
泡一杯茶很容易。首先，需要把水烧开。\
在等待期间，拿一个杯子并把茶包放进去。\
一旦水足够热，就把它倒在茶包上。\
等待一会儿，让茶叶浸泡。几分钟后，取出茶包。\
如果你愿意，可以加一些糖或牛奶调味。\
就这样，你可以享受一杯美味的茶了。
"""
prompt = f"""
您将获得由三个引号括起来的文本。\
如果它包含一系列的指令，则需要按照以下格式重新编写这些指令：

第一步 - ...
第二步 - …
…
第N步 - …

如果文本中不包含一系列的指令，则直接写“未提供步骤”。"
\"\"\"{text_1}\"\"\"
"""
# response = get_completions_for_prompt(prompt)
# print("Text 1 的总结:")
# print(response)

# 无步骤的文本
text_2 = f"""
今天阳光明媚，鸟儿在歌唱。\
这是一个去公园散步的美好日子。\
鲜花盛开，树枝在微风中轻轻摇曳。\
人们外出享受着这美好的天气，有些人在野餐，有些人在玩游戏或者在草地上放松。\
这是一个完美的日子，可以在户外度过并欣赏大自然的美景。
"""
prompt = f"""
您将获得由三个引号括起来的文本。\
如果它包含一系列的指令，则需要按照以下格式重新编写这些指令：

第一步 - ...
第二步 - …
…
第N步 - …

如果文本中不包含一系列的指令，则直接写“未提供步骤”。"
\"\"\"{text_2}\"\"\"
"""
# response = get_completions_for_prompt(prompt)
# print("Text 2 的总结:")
# print(response)

prompt = f"""
你的任务是以一致的风格回答问题。

<孩子>: 教我耐心。

<祖父母>: 挖出最深峡谷的河流源于一处不起眼的泉眼；最宏伟的交响乐从单一的音符开始；最复杂的挂毯以一根孤独的线开始编织。

<孩子>: 教我韧性。
"""
# response = get_completions_for_prompt(prompt)
# print(response)

text = f"""
在一个迷人的村庄里，兄妹杰克和吉尔出发去一个山顶井里打水。\
他们一边唱着欢乐的歌，一边往上爬，\
然而不幸降临——杰克绊了一块石头，从山上滚了下来，吉尔紧随其后。\
虽然略有些摔伤，但他们还是回到了温馨的家中。\
尽管出了这样的意外，他们的冒险精神依然没有减弱，继续充满愉悦地探索。
"""

# example 1
prompt_1 = f"""
执行以下操作：
1-用一句话概括下面用三个反引号括起来的文本。
2-将摘要翻译成法语。
3-在法语摘要中列出每个人名。
4-输出一个 JSON 对象，其中包含以下键：French_summary，num_names。

请用换行符分隔您的答案。

Text:
```{text}```
"""
# response = get_completions_for_prompt(prompt_1)
# print("prompt 1:")
# print(response)

prompt_2 = f"""
1-用一句话概括下面用<>括起来的文本。
2-将摘要翻译成英语。
3-在英语摘要中列出每个名称。
4-输出一个 JSON 对象，其中包含以下键：English_summary，num_names。

请使用以下格式：
文本：<要总结的文本>
摘要：<摘要>
翻译：<摘要的翻译>
名称：<英语摘要中的名称列表>
输出 JSON：<带有 English_summary 和 num_names 的 JSON>

Text: <{text}>
"""
# response = get_completions_for_prompt(prompt_2)
# print("\nprompt 2:")
# print(response)

# prompt = f"""
# 判断学生的解决方案是否正确。
#
# 问题:
# 我正在建造一个太阳能发电站，需要帮助计算财务。
#
#     土地费用为 100美元/平方英尺
#     我可以以 250美元/平方英尺的价格购买太阳能电池板
#     我已经谈判好了维护合同，每年需要支付固定的10万美元，并额外支付每平方英尺10美元
#     作为平方英尺数的函数，首年运营的总费用是多少。
#
# 学生的解决方案：
# 设x为发电站的大小，单位为平方英尺。
# 费用：
#
#     土地费用：100x
#     太阳能电池板费用：250x
#     维护费用：100,000美元+100x
#     总费用：100x+250x+100,000美元+100x=450x+100,000美元
# """
# prompt = f"""
# 请判断学生的解决方案是否正确，请通过如下步骤解决这个问题：
#
# 步骤：
#
#     首先，自己解决问题。
#     然后将你的解决方案与学生的解决方案进行比较，并评估学生的解决方案是否正确。在自己完成问题之前，请勿决定学生的解决方案是否正确。
#
# 使用以下格式：
#
#     问题：问题文本
#     学生的解决方案：学生的解决方案文本
#     实际解决方案和步骤：实际解决方案和步骤文本
#     学生的解决方案和实际解决方案是否相同：是或否
#     学生的成绩：正确或不正确
#
# 问题：
#
#     我正在建造一个太阳能发电站，需要帮助计算财务。
#     - 土地费用为每平方英尺100美元
#     - 我可以以每平方英尺250美元的价格购买太阳能电池板
#     - 我已经谈判好了维护合同，每年需要支付固定的10万美元，并额外支付每平方英尺10美元
#     作为平方英尺数的函数，首年运营的总费用是多少。
#
# 学生的解决方案：
#
#     设x为发电站的大小，单位为平方英尺。
#     费用：
#     1. 土地费用：100x
#     2. 太阳能电池板费用：250x
#     3. 维护费用：100,000+100x
#     总费用：100x+250x+100,000+100x=450x+100,000
#
# 实际解决方案和步骤：
# """
# response = get_completions_for_prompt(prompt)
# print(response)

prompt = f"""
告诉我 Boie 公司生产的 AeroGlide UltraSlim Smart Toothbrush 的相关信息
"""
response = get_completions_for_prompt(prompt)
print(response)
