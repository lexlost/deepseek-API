from openai import OpenAI

client = OpenAI(
    api_key="sk-374b4d5bdddf45658fc28aeff7a7e56b",
    base_url="https://api.deepseek.com"
)

# 聊天记录，一开始是空的
history = []

while True:
    # 等你输入问题
    user_input = input("你：")

    # 输入"退出"就结束程序
    if user_input == "退出":
        print("再见！")
        break

    # 把你说的话加到聊天记录里
    history.append({"role": "user", "content": user_input})

    # 把完整的聊天记录发给 DeepSeek
    response = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=history
    )

    # 拿到 AI 的回复
    reply = response.choices[0].message.content

    # 把 AI 的回复也加到聊天记录里（这样下次它就"记得"了）
    history.append({"role": "assistant", "content": reply})

    # 显示回复
    print(f"AI:{reply}")
