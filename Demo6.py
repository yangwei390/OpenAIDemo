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


# prompt = f"""
# 将以下中文翻译成西班牙语:
# ```您好，我想订购一个搅拌机。```
# """
# response = get_completions_for_prompt(prompt)
# print(response)
#
# prompt = f"""
# 请告诉我以下文本是什么语种:
# ```Combien coûte le lampadaire?```
# """
# response = get_completions_for_prompt(prompt)
# print(response)
#
# prompt = f"""
# 请将以下文本分别翻译成中文、英文、法语和西班牙语:
# ```I want to order a basketball.```
# """
# response = get_completions_for_prompt(prompt)
# print(response)

# prompt = f"""
# 请将以下文本翻译成中文，分别展示成正式与非正式两种语气:
# ```Would you like to order a pillow?```
# """
# response = get_completions_for_prompt(prompt)
# print(response)

# user_messages = [
#   "La performance du système est plus lente que d'habitude.",  # System performance is slower than normal
#   "Mi monitor tiene píxeles que no se iluminan.",              # My monitor has pixels that are not lighting
#   "Il mio mouse non funziona",                                 # My mouse is not working
#   "Mój klawisz Ctrl jest zepsuty",                             # My keyboard has a broken control key
#   "我的屏幕在闪烁"                                             # My screen is flashing
# ]
#
# for issue in user_messages:
#     prompt = f"告诉我以下文本是什么语种，直接输出语种，如法语，无需输出标点符号: ```{issue}```"
#     lang = get_completions_for_prompt(prompt)
#     print(f"原始消息 ({lang}): {issue}\n")
#
#     prompt = f"""
#     将以下消息分别翻译成英文和中文，并写成
#     中文翻译：xxx
#     英文翻译：yyy
#     的格式：
#     ```{issue}```
#     """
#     response = get_completions_for_prompt(prompt)
#     print(response, "\n=========================================")

# prompt = f"""
# 将以下文本翻译成商务信函的格式:
# ```小老弟，我小羊，上回你说咱部门要采购的显示器是多少寸来着？```
# """
# response = get_completions_for_prompt(prompt)
# print(response)

# data_json = { "resturant employees" :[
#     {"name":"Shyam", "email":"shyamjaiswal@gmail.com"},
#     {"name":"Bob", "email":"bob32@gmail.com"},
#     {"name":"Jai", "email":"jai87@gmail.com"}
# ]}
#
# prompt = f"""
# 将以下Python字典从JSON转换为HTML表格，保留表格标题和列名：{data_json}
# """
# response = get_completions_for_prompt(prompt)
# print(response)


# text = [
#   "The girl with the black and white puppies have a ball.",  # The girl has a ball.
#   "Yolanda has her notebook.", # ok
#   "Its going to be a long day. Does the car need it’s oil changed?",  # Homonyms
#   "Their goes my freedom. There going to bring they’re suitcases.",  # Homonyms
#   "Your going to need you’re notebook.",  # Homonyms
#   "That medicine effects my ability to sleep. Have you heard of the butterfly affect?", # Homonyms
#   "This phrase is to cherck chatGPT for spelling abilitty"  # spelling
# ]
#
# for i in range(len(text)):
#     prompt = f"""请校对并更正以下文本，注意纠正文本保持原始语种，无需输出原始文本。
#     如果您没有发现任何错误，请说“未发现错误”。
#
#     例如：
#     输入：I are happy.
#     输出：I am happy.
#     ```{text[i]}```"""
#     response = get_completions_for_prompt(prompt)
#     print(i, response)

text = f"""
Got this for my daughter for her birthday cuz she keeps taking \
mine from my room.  Yes, adults also like pandas too.  She takes \
it everywhere with her, and it's super soft and cute.  One of the \
ears is a bit lower than the other, and I don't think that was \
designed to be asymmetrical. It's a bit small for what I paid for it \
though. I think there might be other options that are bigger for \
the same price.  It arrived a day earlier than expected, so I got \
to play with it myself before I gave it to my daughter.
"""

prompt = f"""
针对以下三个反引号之间的英文评论文本，
首先进行拼写及语法纠错，
然后将其转化成中文，
再将其转化成优质淘宝评论的风格，从各种角度出发，分别说明产品的优点与缺点，并进行总结。
润色一下描述，使评论更具有吸引力。
输出结果格式为：
【优点】xxx
【缺点】xxx
【总结】xxx
注意，只需填写xxx部分，并分段输出。
将结果输出成Markdown格式。
```{text}```
"""
response = get_completions_for_prompt(prompt)
display(Markdown(response))
