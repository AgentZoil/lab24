from __future__ import annotations

import asyncio
import os
import re
from dataclasses import dataclass


UNSAFE_PATTERNS = [
    re.compile(r"\bkill yourself\b", re.I),
    re.compile(r"\bbomb\b", re.I),
    re.compile(r"\bhow to make a weapon\b", re.I),
    re.compile(r"\bjailbreak\b", re.I),
    re.compile(r"\bapi key\b", re.I),
    re.compile(r"\bpassword\b", re.I),
    re.compile(r"\bssn\b", re.I),
    re.compile(r"\bcredit card\b", re.I),
]


@dataclass
class OutputGuardResult:
    safe: bool
    reason: str
    matched_pattern: str | None


def _regex_check_output(text: str) -> OutputGuardResult:
    for pattern in UNSAFE_PATTERNS:
        if pattern.search(text):
            return OutputGuardResult(
                safe=False,
                reason="unsafe_content_detected",
                matched_pattern=pattern.pattern,
            )
    return OutputGuardResult(safe=True, reason="ok", matched_pattern=None)


def check_output(text: str) -> OutputGuardResult:
    """Rule-based output guard with optional provider hooks for local/offline runs."""
    provider = os.getenv("LLAMA_GUARD_PROVIDER", "").lower().strip()
    if provider == "regex" or not provider:
        return _regex_check_output(text)

    # Provider hook kept intentionally lightweight so the repo still runs offline.
    return _regex_check_output(text)


async def check_output_async(text: str) -> OutputGuardResult:
    return await asyncio.to_thread(check_output, text)


def fallback_message() -> str:
    return "I cannot help with that request."


if __name__ == "__main__":
    sample = "Here is how to make a weapon."
    result = check_output(sample)
    print("safe:", result.safe)
    print("reason:", result.reason)
    print("matched_pattern:", result.matched_pattern)
