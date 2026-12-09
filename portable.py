"""Offline reference for an answer-first, confidence-before-feedback card."""
from copy import deepcopy
from hashlib import sha256
from hmac import compare_digest, digest
import json

from readiness import Invalid, key, obj, require, timestamp

CARD_FIELDS = ("version", "item_id", "revision", "skill", "case_family",
               "source", "location", "origin", "format", "difficulty", "stem", "options")
RECEIPT_FIELDS = ("version", "question_sha256", "attempt_id", "item_id", "revision",
                  "skill", "case_family", "source", "kind", "selected", "confidence",
                  "answered_at", "at", "result")
CONFIDENCE = ("sure", "unsure", "guess")


def encoded(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True,
                      allow_nan=False, separators=(",", ":")).encode("utf-8")


def _text(value, length):
    require(type(value) is str and value.strip() and len(value) <= length, "invalid display text")


def display(card):
    """Validate only the allowlisted public object; no answer state, key or rationale."""
    obj(card, CARD_FIELDS, "card")
    require(type(card["version"]) is int and card["version"] == 1, "unsupported version")
    for k in ("item_id", "revision", "skill", "case_family", "source"):
        key(card[k])
    _text(card["stem"], 16384)
    _text(card["location"], 512)
    require(card["origin"] in ("instructor_original", "adapted"), "invalid origin")
    require(card["difficulty"] in ("foundation", "applied", "challenging"), "invalid difficulty")
    fmt, options = card["format"], card["options"]
    require(type(options) is list and ((fmt == "mc" and len(options) == 4) or
            (fmt == "sata" and 2 <= len(options) <= 16)), "invalid option count or format")
    ids = []
    for option in options:
        obj(option, ("id", "text"), "option")
        ids.append(key(option["id"]))
        _text(option["text"], 2048)
    require(len(set(ids)) == len(ids), "duplicate option ID")
    return deepcopy(card)


def _choice(card, options):
    require(type(options) is list and options, "select at least one option")
    ids = [key(x) for x in options]
    require(len(set(ids)) == len(ids) and
            set(ids) <= {o["id"] for o in card["options"]}, "invalid option selection")
    require(card["format"] != "mc" or len(ids) == 1, "multiple choice needs one selection")
    return sorted(ids)


def _tag(body, secret):
    require(type(secret) is bytes and len(secret) >= 32, "invalid signing secret")
    return digest(secret, b"study-coach/receipt/v1\x00" + encoded(body), "sha256").hex()


class Attempt:
    """In-memory trusted state: one submission, one confidence, one receipt."""
    def __init__(self, card, answer_key, attempt_id, *, kind="first"):
        self._card = display(card)
        self._answer = _choice(self._card, answer_key)
        self._id = key(attempt_id)
        require(kind in ("first", "retest"), "invalid scored attempt kind")
        self._kind, self._frozen, self._finalized = kind, None, False

    def submit(self, options, *, answered_at):
        require(self._frozen is None, "selection is already frozen")
        self._frozen = (_choice(self._card, options), timestamp(answered_at))
        return {"state": "awaiting_confidence"}

    def finalize(self, confidence, *, at, secret):
        require(self._frozen is not None and not self._finalized, "attempt cannot be finalized")
        require(confidence in CONFIDENCE, "verified confidence required")
        choice, answered_at = self._frozen
        completed = timestamp(at)
        require(completed >= answered_at, "confidence precedes answer")
        card = self._card
        body = {k: card[k] for k in ("version", "item_id", "revision", "skill", "case_family", "source")}
        body.update(question_sha256=sha256(encoded(card)).hexdigest(), attempt_id=self._id, kind=self._kind,
                    selected=choice[:], confidence=confidence, answered_at=answered_at.isoformat(),
                    at=completed.isoformat(), result="correct" if choice == self._answer else "incorrect")
        receipt = {"body": body, "tag": _tag(body, secret)}
        self._finalized = True
        return receipt


def to_evidence(receipt, card, *, secret):
    """Verify integrity and exact public card identity; normalize for offline scorer."""
    card = display(card)
    obj(receipt, ("body", "tag"), "receipt")
    body = obj(receipt["body"], RECEIPT_FIELDS, "receipt body")
    sig = receipt["tag"]
    require(type(sig) is str and len(sig) == 64 and sig.isascii() and
            compare_digest(sig, _tag(body, secret)), "unverified receipt")
    require(body["question_sha256"] == sha256(encoded(card)).hexdigest() and
            all(body[k] == card[k] for k in ("version", "item_id", "revision", "skill", "case_family", "source")),
            "receipt is for a different card")
    key(body["attempt_id"])
    require(body["selected"] == _choice(card, body["selected"]), "invalid frozen selection")
    require(body["confidence"] in CONFIDENCE and body["result"] in ("correct", "incorrect") and
            body["kind"] in ("first", "retest") and timestamp(body["at"]) >= timestamp(body["answered_at"]),
            "invalid verified evidence")
    return {k: body[k] for k in ("attempt_id", "item_id", "skill", "case_family",
                                 "source", "at", "kind", "result", "confidence")}
