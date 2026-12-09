"""Shared helpers for the examples."""

import os

from dotenv import load_dotenv

from beeai_framework.backend import ChatModel

load_dotenv()

DEFAULT_MODEL = "granite3.3"


def get_llm() -> ChatModel:
    """Return an Ollama chat model, chosen by the OLLAMA_MODEL env var."""
    model = os.getenv("OLLAMA_MODEL", DEFAULT_MODEL)
    return ChatModel.from_name(f"ollama:{model}")
