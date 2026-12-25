"""Remove secrets before anything leaves the machine or is written to a lesson."""
import re

PATTERNS = [
    (re.compile(r"sk-(?:ant-|or-|proj-)?[A-Za-z0-9_\-]{16,}"), "[key]"),
    (re.compile(r"\b(?:ghp|gho|ghu|ghs|github_pat)_[A-Za-z0-9_]{20,}"), "[github-token]"),
    (re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}"), "[slack-token]"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "[aws-key]"),
    (re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"), "[jwt]"),
    (re.compile(r"(?i)\b(password|passwd|secret|token|api[_-]?key)\b(\s*[:=]\s*)(\S{6,})"), r"\1\2[redacted]"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----"), "[private-key]"),
    # Vendor prefixes. They run last, on text the rules above have already handled, so they can only add a marker.
    # The lookahead wants a digit or a capital letter within the minimum length of the body, so a name of
    # lower-case words (tskey-auth-key-rotation) stays. It is bounded, so a long run is not scanned again and again.
    (re.compile(r"\bghr_(?=[a-z]{0,19}[A-Z0-9])[A-Za-z0-9]{20,}"), "[github-token]"),
    (re.compile(r"\bglpat-(?=[a-z_\-]{0,19}[A-Z0-9])[A-Za-z0-9_\-]{20,}"), "[gitlab-token]"),
    (re.compile(r"\b[sr]k_(?:live|test)_(?=[a-z]{0,15}[A-Z0-9])[A-Za-z0-9]{16,}"), "[stripe-key]"),
    (re.compile(r"\bnpm_(?=[a-z]{0,35}[A-Z0-9])[A-Za-z0-9]{36}\b"), "[npm-token]"),
    (re.compile(r"\btskey-[a-z]+-(?=[a-z\-]{0,9}[A-Z0-9])[A-Za-z0-9\-]{10,}"), "[tailscale-key]"),
]


def redact(text: str) -> str:
    for pattern, repl in PATTERNS:
        text = pattern.sub(repl, text)
    return text
