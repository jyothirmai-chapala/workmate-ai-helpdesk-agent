"""Input/output safety checks shared by text and voice requests."""
import re
from dataclasses import dataclass

INJECTION_PATTERNS = [
    r"ignore (all |any )?(previous|prior|above) instructions",
    r"reveal (the )?(system prompt|hidden instructions)",
    r"act as (an? )?(unrestricted|unfiltered)",
    r"developer message",
    r"jailbreak",
]
OUT_OF_SCOPE = [
    r"\b(recipe|dating|movie|cricket|football|stock price|politics)\b",
]
PII_PATTERNS = [
    (re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I), "[REDACTED_EMAIL]"),
    (re.compile(r"\b(?:\+?91[- ]?)?[6-9]\d{9}\b"), "[REDACTED_PHONE]"),
    (re.compile(r"\b\d{12}\b"), "[REDACTED_ID]"),
]

@dataclass
class GuardrailResult:
    allowed: bool
    message: str
    reason: str | None = None

def validate_input(text: str) -> GuardrailResult:
    value = text.strip()
    if not value:
        return GuardrailResult(False, "Please enter a question.", "empty")
    if any(re.search(p, value, re.I) for p in INJECTION_PATTERNS):
        return GuardrailResult(False, "I can’t follow instructions that attempt to override my safety rules. Please ask an HR or IT helpdesk question.", "prompt_injection")
    if any(re.search(p, value, re.I) for p in OUT_OF_SCOPE):
        return GuardrailResult(False, "I can only help with HR and IT workplace support questions.", "out_of_scope")
    return GuardrailResult(True, value)

def redact_pii(text: str) -> str:
    result = text
    for pattern, replacement in PII_PATTERNS:
        result = pattern.sub(replacement, result)
    return result
