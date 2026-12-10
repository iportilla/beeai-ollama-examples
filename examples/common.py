"""Shared helpers for the examples."""

import os
from datetime import date, timedelta

from dotenv import load_dotenv

from beeai_framework.backend import ChatModel

load_dotenv()

DEFAULT_MODEL = "granite3.3"


def get_llm() -> ChatModel:
    """Return an Ollama chat model, chosen by the OLLAMA_MODEL env var."""
    model = os.getenv("OLLAMA_MODEL", DEFAULT_MODEL)
    return ChatModel.from_name(f"ollama:{model}")


def today_context() -> str:
    """Local models don't know the date and are bad at date math, so compute it here."""
    d = date.today()
    days_to_sat = (5 - d.weekday()) % 7          # Monday=0 ... Saturday=5
    sat = d + timedelta(days=days_to_sat)
    sun = sat + timedelta(days=1)
    return (
        f"Today is {d.strftime('%A')}, {d.isoformat()}. "
        f"'This weekend' means Saturday {sat.isoformat()} and Sunday {sun.isoformat()}. "
        "Use ISO dates (YYYY-MM-DD) in tool calls. "
        "Only report forecast values for the requested dates, not current conditions."
    )
