import openai

openai.api_key = "YOUR_OPENAI_API_KEY"

def summarize_text(text):
    response = openai.ChatCompletion.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": "你是一个读书助手，帮用户总结书籍。"},
            {"role": "user", "content": f"请总结以下文本内容：{text[:2000]}"}
        ],
        max_tokens=300
    )
    return response.choices[0].message.content