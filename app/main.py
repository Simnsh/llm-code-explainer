import argparse

from app.ollama_client import stream_ollama
from app.openai_client import stream_openai


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Ask a technical question and get an explanation from OpenAI or Ollama."
    )
    parser.add_argument(
        "question",
        nargs="*",
        help="Question to ask. If omitted, the CLI will prompt for it.",
    )
    parser.add_argument(
        "--provider",
        choices=("openai", "ollama", "both"),
        default="both",
        help="Which backend to query.",
    )
    return parser.parse_args()


def _read_question(args: argparse.Namespace) -> str:
    if args.question:
        question = " ".join(args.question).strip()
    else:
        question = input("Enter your technical question: ").strip()

    if not question:
        raise SystemExit("A question is required.")
    return question


def _print_stream(label: str, chunks) -> None:
    print(f"\n{label} response:\n")
    for chunk in chunks:
        print(chunk, end="", flush=True)
    print()


def main() -> None:
    args = parse_args()
    question = _read_question(args)

    if args.provider in ("openai", "both"):
        _print_stream("OpenAI", stream_openai(question))

    if args.provider in ("ollama", "both"):
        _print_stream("Ollama", stream_ollama(question))


if __name__ == "__main__":
    main()
