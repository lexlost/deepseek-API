import gradio as gr
from openai import OpenAI

client = OpenAI(api_key="sk-374b4d5bdddf45658fc28aeff7a7e56b", base_url="https://api.deepseek.com")

def chat(message, history):
    messages = []
    for user_msg, ai_msg in history:
        messages.append({"role": "user", "content": user_msg})
        messages.append({"role": "assistant", "content": ai_msg})
    messages.append({"role": "user", "content": message})

    response = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=messages
    )
    return response.choices[0].message.content

gr.ChatInterface(fn=chat, title="我的 DeepSeek 聊天").launch()