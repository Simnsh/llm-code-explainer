SYSTEM_PROMPT = (
    "You are a precise technical tutor. Explain code and engineering concepts "
    "clearly, include the reasoning behind the answer, and call out any "
    "important caveats."
)


def build_explanation_prompt(question: str) -> str:
    cleaned_question = question.strip()
    if not cleaned_question:
        raise ValueError("Question cannot be empty.")
    return cleaned_question


def build_messages(question: str) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": build_explanation_prompt(question)},
    ]
