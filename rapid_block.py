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
    """Synchronous, key-free interaction reference; caller owns delivery and storage.

    One state contains the ordered committed prefix, current selection and local
    emission latch. The latch means an emission was requested, NOT received.
    """
    def __init__(self, block):
        self._block = validate_block(block)
        self._digest = block_digest(self._block)
        self._state = {"responses": [], "selected": [], "emitted": False}

    def current(self):
        i = len(self._state["responses"])
        return deepcopy(self._block["items"][i]) if i < len(self._block["items"]) else None

    def _card(self, item_id):
        item = self.current()
        require(item is not None and item["card"]["item_id"] == item_id,
                "stale or completed question")
        return item["card"]

    def selected(self):
        return list(self._state["selected"])

    def confidence_enabled(self):
        return self.current() is not None and bool(self._state["selected"])

    def select(self, item_id, option_id):
        """Select one option, or toggle a multiple-response choice; no commit."""
        card = self._card(item_id)
        require(option_id in {o["id"] for o in card["options"]}, "invalid option")
        current = self._state["selected"]
        if card["format"] == "mc":
            choices = [option_id]
        else:
            choices = [x for x in current if x != option_id] if option_id in current else current + [option_id]
        self._state = {**self._state, "selected": sorted(choices)}
        return {"selected": self.selected(), "confidence_enabled": self.confidence_enabled()}

    def _receipt(self, rows):
        return {"version": 1, "block_id": self._block["block_id"],
                "manifest_sha256": self._digest, "responses": deepcopy(rows)}

    def _commit(self, item_id, selected, confidence, *, emit_final):
        card = self._card(item_id)
        require(confidence in CONFIDENCE, "confidence required")
        choices = _choice(card, selected)
        rows = self._state["responses"] + [{"item_id": item_id, "selected": choices,
                                            "confidence": confidence}]
        complete = len(rows) == len(self._block["items"])
        receipt = None
        if complete and emit_final:
            require(not self._state["emitted"], "already emitted")
            # Build and validate the exact final array before changing state.
            receipt = validate_receipt(self._block, self._receipt(rows),
                                       expected_digest=self._digest)
        self._state = {"responses": rows, "selected": [],
                       "emitted": self._state["emitted"] or receipt is not None}
        return {"committed": len(rows), "complete": complete, "receipt": receipt}

    def commit(self, item_id, selected, confidence):
        """Backward-compatible explicit choice + confidence commit."""
        r = self._commit(item_id, selected, confidence, emit_final=False)
        return {"committed": r["committed"], "complete": r["complete"]}

    def confirm(self, item_id, confidence):
        """Confidence tap: freeze selection, advance once, return final receipt only."""
        self._card(item_id)
        require(self.confidence_enabled(), "select an answer first")
        return self._commit(item_id, self.selected(), confidence, emit_final=True)

    def checkpoint(self):
        """Legacy nonempty receipt; no selection or keys."""
        return validate_receipt(self._block, self._receipt(self._state["responses"]),
                                expected_digest=self._digest, allow_partial=True)

    def finish(self):
        """Legacy explicit emission, once; never automatically replay an emission."""
        require(self.current() is None and not self._state["emitted"],
                "incomplete or already emitted block")
        r = self.checkpoint()
        self._state = {**self._state, "emitted": True}
        return r

    def recovery(self):
        """Copyable local checkpoint, including zero commits or an unsent choice.

        Treat as private and untrusted on return. An uncommitted choice is not
        a scored response. Copy is not a server save or proof of delivery.
        """
        item = self.current()
        return {**self._receipt(self._state["responses"]),
                "current_item_id": item["card"]["item_id"] if item else None,
                "selected": self.selected(), "delivery_requested": self._state["emitted"]}

    @classmethod
    def restore(cls, block, recovery, *, expected_digest, verified_prefix):
        """Restore original ordered block after caller reconciles authoritative saves.

        verified_prefix is the actual verified saved prefix (empty if verified
        none). A longer or conflicting saved prefix requires reconciliation;
        never overwrite it. An already requested final receipt remains latched,
        available for copy/readback but never auto-resubmitted.
        """
        session = cls(block)
        require(type(expected_digest) is str and expected_digest.isascii() and
                compare_digest(session._digest, expected_digest), "changed block manifest")
        obj(recovery, ("version", "block_id", "manifest_sha256", "responses",
                       "current_item_id", "selected", "delivery_requested"), "recovery")
        require(type(recovery["version"]) is int and recovery["version"] == 1 and
                recovery["block_id"] == session._block["block_id"] and
                recovery["manifest_sha256"] == session._digest, "wrong recovery block")
        def prefix(rows):
            array(rows, "recovery responses")
            if not rows:
                return []
            return validate_receipt(session._block, session._receipt(rows),
                                    expected_digest=session._digest, allow_partial=True)["responses"]
        rows = prefix(recovery["responses"])
        saved = prefix(verified_prefix)
        require(len(saved) <= len(rows) and rows[:len(saved)] == saved,
                "saved prefix differs; reconcile before resuming")
        session._state["responses"] = rows
        item = session.current()
        current_id = item["card"]["item_id"] if item else None
        require(recovery["current_item_id"] == current_id, "wrong current item")
        choices = array(recovery["selected"], "uncommitted selection")
        if choices:
            require(item is not None, "completed block cannot have a selection")
            choices = _choice(item["card"], choices)
        require(type(recovery["delivery_requested"]) is bool and
                (not recovery["delivery_requested"] or item is None), "invalid delivery latch")
        session._state = {"responses": rows, "selected": list(choices),
                          "emitted": recovery["delivery_requested"]}
        return session


def validate_chat_receipt(block, block_id, responses, *, expected_digest, allow_partial=False):
    """Normalize the native chat's letter receipt against the pinned manifest."""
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
    receipt={"version":1,"block_id":block_id,"manifest_sha256":expected_digest,"responses":normalized}
    return validate_receipt(b,receipt,expected_digest=expected_digest,allow_partial=allow_partial)
