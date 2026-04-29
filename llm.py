from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_content(topic: str, style: str = "专业") -> str:
    prompt = f"""
请围绕主题“{topic}”生成一篇内容。
风格：{style}
要求：
- 吸引人
- 结构清晰
- 适合社交媒体发布
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )

    return response.choices[0].message.content
