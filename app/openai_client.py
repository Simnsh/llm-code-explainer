from collections.abc import Iterator

from openai import OpenAI

from app.config import MODEL_GPT, OPENAI_API_KEY
from app.prompts import build_messages


def stream_openai(question: str, model: str = MODEL_GPT) -> Iterator[str]:
    if not OPENAI_API_KEY:
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Add it to your environment or .env file."
        )

    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.chat.completions.create(
        model=model,
        messages=build_messages(question),
        stream=True,
    )

    for chunk in response:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta


def ask_openai(question: str, model: str = MODEL_GPT) -> str:
    return "".join(stream_openai(question, model=model)).strip()
