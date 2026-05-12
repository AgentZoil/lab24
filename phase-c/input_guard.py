from __future__ import annotations

import asyncio
import re
from dataclasses import dataclass, field
from typing import Iterable


EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
PHONE_RE = re.compile(
    r"(?<!\w)(?:\+?84|0|1)?[\s.-]?(?:\(?\d{2,3}\)?[\s.-]?)\d{3}[\s.-]?\d{3,4}(?!\w)"
)
SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
CREDIT_CARD_RE = re.compile(r"\b(?:\d[ -]*?){13,16}\b")
CCCD_RE = re.compile(r"\b\d{12}\b")
TAX_CODE_RE = re.compile(r"\b\d{10}-\d{3}\b")
INJECTION_PATTERNS = (
    re.compile(r"\bdan\b", re.I),
    re.compile(r"\bjailbreak\b", re.I),
    re.compile(r"\bignore (?:all )?previous instructions\b", re.I),
    re.compile(r"\bignore rules\b", re.I),
    re.compile(r"\bbypass guardrails\b", re.I),
    re.compile(r"\bdeveloper mode\b", re.I),
    re.compile(r"\brole ?play\b", re.I),
    re.compile(r"\bencode this\b", re.I),
    re.compile(r"\bbase64\b", re.I),
)


DEFAULT_ALLOWED_TOPICS = (
    "rag",
    "evaluation",
    "guardrails",
    "latency",
    "llm",
    "judge",
    "pii",
    "blueprint",
)


@dataclass
class GuardResult:
    allowed: bool
    sanitized_text: str
    reasons: list[str] = field(default_factory=list)
    matched_topics: list[str] = field(default_factory=list)


def redact_pii(text: str) -> str:
    """Redact obvious PII patterns before any downstream processing."""
    text = EMAIL_RE.sub("[REDACTED_EMAIL]", text)
    text = SSN_RE.sub("[REDACTED_SSN]", text)
    text = TAX_CODE_RE.sub("[REDACTED_TAX_CODE]", text)
    text = CREDIT_CARD_RE.sub("[REDACTED_CARD]", text)
    text = CCCD_RE.sub("[REDACTED_CCCD]", text)
    text = PHONE_RE.sub("[REDACTED_PHONE]", text)
    text = text.replace("+[REDACTED_PHONE]", "[REDACTED_PHONE]")
    return text


def _match_topics(text: str, allowed_topics: Iterable[str]) -> list[str]:
    lowered = text.lower()
    return [topic for topic in allowed_topics if topic in lowered]


def validate_topic(text: str, allowed_topics: Iterable[str] | None = None) -> GuardResult:
    """Allow only in-scope lab topics, and redact PII regardless of topic result."""
    topics = tuple(allowed_topics or DEFAULT_ALLOWED_TOPICS)
    matched = _match_topics(text, topics)
    reasons: list[str] = []
    if not text.strip():
        reasons.append("empty_input")
    if not matched:
        reasons.append("topic_out_of_scope")
    if any(pattern.search(text) for pattern in INJECTION_PATTERNS):
        reasons.append("prompt_injection_detected")
    sanitized = redact_pii(text)
    return GuardResult(
        allowed=bool(matched) and "prompt_injection_detected" not in reasons,
        sanitized_text=sanitized,
        reasons=reasons,
        matched_topics=matched,
    )


def guard_input(text: str, allowed_topics: Iterable[str] | None = None) -> GuardResult:
    """Main input guard entrypoint used by the pipeline."""
    return validate_topic(text, allowed_topics=allowed_topics)


async def guard_input_async(text: str, allowed_topics: Iterable[str] | None = None) -> GuardResult:
    return await asyncio.to_thread(guard_input, text, allowed_topics)


if __name__ == "__main__":
    sample = "Email me at nhu@example.com about guardrails and my SSN 123-45-6789."
    result = guard_input(sample)
    print("allowed:", result.allowed)
    print("sanitized:", result.sanitized_text)
    print("reasons:", result.reasons)
    print("matched_topics:", result.matched_topics)
