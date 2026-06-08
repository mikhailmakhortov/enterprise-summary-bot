from openai import OpenAI

from app.core.config import Config

client = OpenAI(api_key=Config.OPENAI_API_KEY)


def summarize(text: str) -> str:
    if not Config.OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY is not configured")

    response = client.chat.completions.create(
        model=Config.OPENAI_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "Ты аналитик чатов. Делай краткую структурированную сводку: "
                    "главные темы, решения, задачи, вопросы и важные ссылки."
                ),
            },
            {"role": "user", "content": text},
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content or ""

