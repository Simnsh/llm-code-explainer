from collections.abc import Iterator

from openai import OpenAI

from app.config import MODEL_LLAMA, OLLAMA_BASE_URL
from app.prompts import build_messages


def stream_ollama(question: str, model: str = MODEL_LLAMA) -> Iterator[str]:
    client = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")
    response = client.chat.completions.create(
        model=model,
        messages=build_messages(question),
        stream=True,
    )

    for chunk in response:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta


def ask_ollama(question: str, model: str = MODEL_LLAMA) -> str:
    return "".join(stream_ollama(question, model=model)).strip()
