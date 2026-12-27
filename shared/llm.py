"""Tiny helper for calling a free-tier LLM API (Google AI Studio / Gemini).

Uses only the Python standard library (urllib) — nothing to install.
The API key is read from the GEMINI_API_KEY environment variable; it is
never printed, stored, or hard-coded here or in any notebook.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"
MODEL = "gemini-flash-latest"       # a current free-tier chat model (change if needed)
EMBED_MODEL = "gemini-embedding-001"  # free-tier embedding model
GET_KEY_URL = "https://aistudio.google.com/apikey"
TIMEOUT_SECONDS = 60

KEY_HELP = (
    "No GEMINI_API_KEY found. Get a free key at "
    f"{GET_KEY_URL}, then set it in Colab Secrets (the key icon in Colab's left "
    "sidebar — add a secret named GEMINI_API_KEY) or, locally, run: "
    "export GEMINI_API_KEY=your-key (or put GEMINI_API_KEY=your-key in a .env "
    "file). Never paste your key into a notebook cell or commit it to a repository."
)


class LLMError(Exception):
    """A friendly, readable problem when calling the LLM."""


def have_key() -> bool:
    """True when GEMINI_API_KEY is set in the environment."""
    return bool(os.environ.get("GEMINI_API_KEY", "").strip())


def _api_key() -> str:
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not key:
        raise LLMError(KEY_HELP)
    return key


def _post(url: str, body: dict) -> dict:
    """POST JSON to the API and return the parsed JSON answer (or a friendly LLMError)."""
    request = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": _api_key()},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        if error.code == 429:
            raise LLMError(
                "The free-tier limit was reached (too many requests). "
                "Wait a moment and try again."
            ) from None
        if error.code in (401, 403):
            raise LLMError(
                "The API rejected the key. Check that your free GEMINI_API_KEY is correct."
            ) from None
        raise LLMError(
            f"The LLM API returned an error (HTTP {error.code}). Please try again."
        ) from None
    except urllib.error.URLError:
        raise LLMError(
            "Could not reach the LLM API — check your internet connection and try again."
        ) from None


def ask(
    prompt: str,
    *,
    system: str | None = None,
    temperature: float | None = None,
    max_tokens: int | None = None,
) -> str:
    """Ask the chat model one prompt and return its reply text."""
    body: dict = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
    if system is not None:
        body["systemInstruction"] = {"parts": [{"text": system}]}
    generation: dict = {}
    if temperature is not None:
        generation["temperature"] = temperature
    if max_tokens is not None:
        generation["maxOutputTokens"] = max_tokens
    if generation:
        body["generationConfig"] = generation

    data = _post(f"{API_BASE}/{MODEL}:generateContent", body)
    try:
        parts = data["candidates"][0]["content"]["parts"]
        return "".join(part.get("text", "") for part in parts).strip()
    except (KeyError, IndexError):
        raise LLMError(
            "The model returned no text (the reply may have been blocked). Try rephrasing."
        ) from None


def embed(texts: list[str]) -> list[list[float]]:
    """Return one embedding vector (a list of numbers) per text."""
    vectors: list[list[float]] = []
    for text in texts:
        body = {"model": f"models/{EMBED_MODEL}", "content": {"parts": [{"text": text}]}}
        data = _post(f"{API_BASE}/{EMBED_MODEL}:embedContent", body)
        try:
            vectors.append(data["embedding"]["values"])
        except (KeyError, TypeError):
            raise LLMError("The embedding API returned no vector. Try again.") from None
    return vectors
