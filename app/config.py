import os

from dotenv import load_dotenv

load_dotenv()

MODEL_GPT = os.getenv("OPENAI_MODEL", "gpt-5-nano")
MODEL_LLAMA = os.getenv("OLLAMA_MODEL", "llama3.2")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
