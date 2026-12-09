"""Key-free rapid practice reference. The authenticated caller owns grading and persistence."""
from copy import deepcopy
from hashlib import sha256
from hmac import compare_digest
from portable import display, encoded, _choice, CONFIDENCE
from readiness import obj, array, key, require
from study_session import MAX_BLOCK_SIZE

def validate_block(block):
    obj(block, ("version", "block_id", "items"), "rapid block")
    require(type(block["version"]) is int and block["version"] == 1, "invalid block version")
    key(block["block_id"])
    rows = array(block["items"], "block items")
    require(1 <= len(rows) <= MAX_BLOCK_SIZE, "unsupported block size")
    ids = set()
    for row in rows:
        obj(row, ("course", "card"), "block item")
        key(row["course"])
        card = display(row["card"])
        require(card["item_id"] not in ids, "duplicate item")
        ids.add(card["item_id"])
    return deepcopy(block)

def block_digest(block):
    return sha256(encoded(validate_block(block))).hexdigest()

def validate_receipt(block, receipt, *, expected_digest, allow_partial=False):
    b = validate_block(block)
    actual = block_digest(b)
    require(type(expected_digest) is str and expected_digest.isascii() and
            compare_digest(actual, expected_digest), "changed block manifest")
    obj(receipt, ("version", "block_id", "manifest_sha256", "responses"), "block receipt")
    require(type(receipt["version"]) is int and receipt["version"] == 1 and
            receipt["block_id"] == b["block_id"] and receipt["manifest_sha256"] == actual,
            "receipt does not match block")
    rows = array(receipt["responses"], "responses")
    require(0 < len(rows) <= len(b["items"]) and
            (allow_partial or len(rows) == len(b["items"])), "incomplete or excessive responses")
    normalized = []
    for row, item in zip(rows, b["items"]):
        obj(row, ("item_id", "selected", "confidence"), "block response")
        c = item["card"]
        require(row["item_id"] == c["item_id"], "wrong order or item ID")
        require(row["confidence"] in CONFIDENCE, "confidence required")
        normalized.append({"item_id": c["item_id"], "selected": _choice(c, row["selected"]),
                           "confidence": row["confidence"]})
    return {"version": 1, "block_id": b["block_id"], "manifest_sha256": actual,
            "responses": normalized}

class BlockSession:
    """In-memory UI reference, with no keys or grading."""
    def __init__(self, block):
        self._block = validate_block(block)
        self._digest = block_digest(self._block)
        self._responses = []
        self._emitted = False

    def current(self):
        i = len(self._responses)
        return deepcopy(self._block["items"][i]) if i < len(self._block["items"]) else None

    def commit(self, item_id, selected, confidence):
        item = self.current()
        require(item is not None and item["card"]["item_id"] == item_id,
                "stale or completed question")
        require(confidence in CONFIDENCE, "confidence required")
        choices = _choice(item["card"], selected)
        self._responses.append({"item_id": item_id, "selected": choices, "confidence": confidence})
        return {"committed": len(self._responses), "complete": self.current() is None}

    def checkpoint(self):
        receipt = {"version": 1, "block_id": self._block["block_id"],
                   "manifest_sha256": self._digest, "responses": deepcopy(self._responses)}
        return validate_receipt(self._block, receipt, expected_digest=self._digest, allow_partial=True)

    def finish(self):
        require(self.current() is None and not self._emitted, "incomplete or already emitted block")
        r = self.checkpoint()
        self._emitted = True
        return r


def validate_chat_receipt(block, block_id, responses, *, expected_digest, allow_partial=False):
    """Normalize native answer letters against a pinned key-free manifest.
    Authenticated delivery and persistence remain caller responsibilities.
    """
    b=validate_block(block)
    require(block_id==b["block_id"],"wrong block ID")
    rows=array(responses,"chat responses")
    require(0<len(rows)<=len(b["items"]),"invalid chat response count")
    normalized=[]
    for r,item in zip(rows,b["items"]):
        obj(r,("id","answers","confidence"),"chat response")
        card=item["card"]
        require(r["id"]==card["item_id"],"wrong chat item ID/order")
        letters=array(r["answers"],"answer letters")
        require(all(type(x) is str and len(x)==1 and "A"<=x<=chr(64+len(card["options"])) for x in letters),"invalid answer letter")
        require(r["confidence"] in ("Sure","Unsure","Guess"),"invalid confidence")
        normalized.append({"item_id":r["id"],"selected":[card["options"][ord(x)-65]["id"] for x in letters],"confidence":r["confidence"].lower()})
    return validate_receipt(b,{"version":1,"block_id":block_id,"manifest_sha256":expected_digest,"responses":normalized},expected_digest=expected_digest,allow_partial=allow_partial)
