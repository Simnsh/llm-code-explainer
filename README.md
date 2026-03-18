# LLM Engineering CLI

This project is a small Python CLI that answers technical questions using either OpenAI, Ollama, or both.

## Project Structure

```text
openai_prompt_proj/
├── app/
│   ├── config.py
│   ├── main.py
│   ├── ollama_client.py
│   ├── openai_client.py
│   └── prompts.py
├── notebooks/
│   └── week1 EXERCISE.ipynb
├── tests/
│   └── test_prompts.py
└── pyproject.toml
```

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project:

```bash
pip install -e .
```

## Environment Variables

The app reads configuration from environment variables or a `.env` file.

```bash
OPENAI_API_KEY=your_openai_key
OPENAI_MODEL=gpt-5-nano
OLLAMA_MODEL=llama3.2
OLLAMA_BASE_URL=http://localhost:11434/v1
```

## Run From The Terminal

Ask OpenAI:

```bash
python3 -m app.main --provider openai "Explain what yield from does"
```

Ask Ollama:

```bash
python3 -m app.main --provider ollama "Explain what yield from does"
```

Ask both:

```bash
python3 -m app.main --provider both "Explain what yield from does"
```

After installation, you can also use the console script:

```bash
week1-exercise --provider openai "Explain what yield from does"
```

## Ollama-Only Setup

If you do not want to use OpenAI and only want to use Ollama, use these settings:

1. Run the CLI with `--provider ollama`.
2. Do not set `OPENAI_API_KEY`.
3. Do not set `OPENAI_MODEL`.
4. Make sure Ollama is running locally.
5. Make sure the configured Ollama model exists, for example `llama3.2`.

Example:

```bash
unset OPENAI_API_KEY
unset OPENAI_MODEL
ollama serve
python3 -m app.main --provider ollama "Explain what yield from does"
```

If your Ollama server is not using the default URL, set:

```bash
export OLLAMA_BASE_URL=http://localhost:11434/v1
```

## Notes

- The CLI uses streaming responses in the terminal.
- OpenAI requires `OPENAI_API_KEY`.
- Ollama does not require an OpenAI key.

## Tests

Run the prompt tests with:

```bash
python3 -m pytest tests/test_prompts.py
```
