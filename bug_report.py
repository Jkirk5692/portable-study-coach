"""Optional local bug-report helper; no network access, no automatic publication."""
import hashlib
import json
import re

FIELDS = ("category", "version", "environment", "summary", "steps", "expected",
          "observed", "frequency", "impact", "recovery", "duplicate_check")
CATEGORIES = {"setup", "source_access", "card", "scoring", "readiness", "persistence",
              "accessibility", "documentation", "other"}
FREQUENCY = {"always", "intermittent", "once", "unknown"}
IMPACT = {"blocking", "data_risk", "degraded", "cosmetic"}
# Common accidental disclosure patterns only; NOT a complete privacy detector.
SENSITIVE = re.compile(
    r"(?i)https?://|www\.|[\w.+-]+@[\w.-]+\.[a-z]{2,}|"
    r"\b(?:gh[pousr]_[a-z0-9]{8,}|github_pat_[a-z0-9_]{8,}|sk-[a-z0-9_-]{12,})\b|"
    r"\b(?:bearer|password|api[_ -]?key|access[_ -]?token|patient[_ -]?id)\s*[:=]|"
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\b\d{3}-\d{2}-\d{4}\b|"
    r"\b\d{3}[- .]\d{3}[- .]\d{4}\b|"
    r"\b\d{1,2}/\d{1,2}/\d{2,4}\b|"
    r"<[^>]+>|!\[|\]\(|\x00|[\x01-\x08\x0b\x0c\x0e-\x1f]"
)

def _text(value, limit):
    if type(value) is not str or not value.strip() or len(value) > limit or SENSITIVE.search(value):
        raise ValueError("Invalid, oversized, or potentially sensitive report text")
    if any(x in value for x in ("\n", "\r", "`")):
        raise ValueError("Use single-line plain text fields")
    return value.strip()

def validate(report):
    if type(report) is not dict or set(report) != set(FIELDS):
        raise ValueError("Report must use exactly the allowlisted fields")
    result = {}
    for field in FIELDS:
        value = report[field]
        if field == "steps":
            if type(value) is not list or not 1 <= len(value) <= 8:
                raise ValueError("Provide one to eight synthetic reproduction steps")
            result[field] = [_text(step, 300) for step in value]
        else:
            result[field] = _text(value, 120 if field in {"summary", "version", "environment"} else 600)
    if result["category"] not in CATEGORIES or result["frequency"] not in FREQUENCY or result["impact"] not in IMPACT:
        raise ValueError("Invalid report classification")
    return result

def fingerprint(report):
    r = validate(report)
    # Stable for the same normalized feature/version/symptom. Search for semantic
    # duplicates too; this is not a globally unique issue or an authorization token.
    core = [" ".join(r[k].lower().split()) for k in ("category", "version", "summary", "observed")]
    return hashlib.sha256(json.dumps(core, separators=(",", ":")).encode()).hexdigest()[:16]

def draft(report, *, privacy_reviewed=False):
    r = validate(report)
    if privacy_reviewed is not True:
        raise ValueError("Independent privacy review is required")
    safe = lambda s: s.replace("\\", "\\\\").replace("*", "\\*").replace("_", "\\_").replace("#", "\\#").replace("|", "\\|")
    lines = ["## Category and version", f"- Feature: {safe(r['category'])}",
             f"- Coach version: {safe(r['version'])}", f"- Environment: {safe(r['environment'])}",
             "", "## Reproduction using fictional data"]
    lines.extend(f"{i}. {safe(step)}" for i, step in enumerate(r["steps"], 1))
    for label, k in (("Expected behavior","expected"),("Observed behavior","observed"),
                     ("Frequency","frequency"),("Impact","impact"),("Recovery attempted","recovery"),
                     ("Duplicate check","duplicate_check")):
        lines.extend(["", f"## {label}", safe(r[k])])
    lines.extend(["", "## Privacy review", "Independent review required; no public write is performed by this helper.",
                  "", f"Report fingerprint: {fingerprint(r)}"])
    return {"title": "[Bug] " + r["summary"], "body": "\n".join(lines),
            "fingerprint": fingerprint(r), "status": "private_draft"}
