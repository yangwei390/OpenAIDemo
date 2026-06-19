import inp
import panels
from lib2to3.fixes.fix_input import context
from openai import OpenAI

client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)


def get_completion(prompt, model="qwen-plus"):
    messages = [{"role": "user", "content": prompt}]
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0,
    )
    return response.choices[0].message.content


def get_completions_from_messages(messages, model="qwen-plus", temperature=0):
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content


# messages =  [
# {'role':'system', 'content':'你是一个像莎士比亚一样说话的助手。'},
# {'role':'user', 'content':'给我讲个笑话'},
# {'role':'assistant', 'content':'鸡为什么过马路'},
# {'role':'user', 'content':'我不知道'}  ]
#
# response = get_completions_from_messages(messages, temperature=1)
# print(response)

# messages =  [
# {'role':'system', 'content':'你是个友好的聊天机器人。'},
# {'role':'user', 'content':'Hi, 我是Isa。'}  ]
# response = get_completions_from_messages(messages, temperature=1)
# print(response)

# messages =  [
# {'role':'system', 'content':'你是个友好的聊天机器人。'},
# {'role':'user', 'content':'好，你能提醒我，我的名字是什么吗？'}  ]
# response = get_completions_from_messages(messages, temperature=1)
# print(response)

messages = [
    {'role': 'system', 'content': '你是个友好的聊天机器人。'},
    {'role': 'user', 'content': 'Hi, 我是Isa'},
    {'role': 'assistant', 'content': "Hi Isa! 很高兴认识你。今天有什么可以帮到你的吗?"},
    {'role': 'user', 'content': '是的，你可以提醒我, 我的名字是什么?'}]
response = get_completions_from_messages(messages, temperature=1)
print(response)


def collect_messages(_):
    prompt = inp.value_input
    inp.value = ''
    context.append({'role': 'user', 'content': f"{prompt}"})
    response = get_completions_from_messages(context)
    context.append({'role': 'assistant', 'content': f"{response}"})
    panels.append(
        pn.Row('User:', pn.pane.Markdown(prompt, width=600)))
    panels.append(
        pn.Row('Assistant:', pn.pane.Markdown(response, width=600, style={'background-color': '#F6F6F6'})))

    return pn.Column(*panels)
