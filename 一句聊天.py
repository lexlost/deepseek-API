from openai import OpenAI

client = OpenAI(
    api_key="sk-374b4d5bdddf45658fc28aeff7a7e56b",
    base_url="https://api.deepseek.com"
)

response = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[
        {"role": "user", "content": "解释什么是AI大模型"}
    ]
)

print(response.choices[0].message.content)