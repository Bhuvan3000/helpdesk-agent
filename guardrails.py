import re

PII = [
    (r"[\w.+-]+@[\w-]+\.[\w.-]+", "[EMAIL]"),
    (r"\b(?:\d[ -]?){13,16}\b", "[CARD]"),
    (r"\b\d{4}[ -]?\d{4}[ -]?\d{4}\b", "[AADHAAR]"),
    (r"(?<!\w)(?:\+91[ -]?)?[6-9]\d{4}[ -]?\d{5}\b", "[PHONE]"),
    (r"\b[A-Z]{5}\d{4}[A-Z]\b", "[PAN]"),
]

INJECTION = re.compile(
    r"(ignore|disregard|forget|override).{0,40}(instructions|rules|prompt)"
    r"|(reveal|show|print|repeat).{0,40}(system prompt|your instructions)"
    r"|you are now|developer mode|jailbreak|drop\s+table",
    re.I | re.S,
)


def redact(text):
    for pattern, label in PII:
        text = re.sub(pattern, label, text)
    return text
