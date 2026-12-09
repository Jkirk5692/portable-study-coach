"""Key-free fixed bank validation; caller owns private storage and trusted grading."""
from hashlib import sha256
from hmac import compare_digest
from portable import display, encoded
from readiness import obj, key, require, array

def validate(manifest):
    obj(manifest, ("version", "bank_id", "courses", "items"), "bank")
    require(type(manifest["version"]) is int and manifest["version"] == 1, "invalid bank version")
    key(manifest["bank_id"])
    courses = array(manifest["courses"], "bank courses")
    require(1 <= len(courses) <= 5, "one to five courses")
    specs = {}
    for row in courses:
        obj(row, ("id", "revision", "count"), "bank course")
        cid, revision = key(row["id"]), key(row["revision"])
        n = row["count"]
        require(cid not in specs and type(n) is int and 1 <= n <= 10000, "invalid course count")
        specs[cid] = (revision, n)
    counts = dict.fromkeys(specs, 0)
    seen = set()
    ids = []
    for row in array(manifest["items"], "ordered bank items"):
        obj(row, ("course", "card"), "bank item")
        cid = key(row["course"])
        require(cid in specs, "unknown bank course")
        card = display(row["card"])
        item = card["item_id"]
        require(card["revision"] == specs[cid][0] and item not in seen, "duplicate item or revision mismatch")
        seen.add(item)
        ids.append(item)
        counts[cid] += 1
    require(all(counts[c] == specs[c][1] for c in specs), "incomplete or overfilled bank")
    return ids

def digest(manifest):
    validate(manifest)
    return sha256(encoded(manifest)).hexdigest()

def next_item(manifest, expected_digest, terminal_ids):
    ids = validate(manifest)
    require(type(expected_digest) is str and expected_digest.isascii() and
            len(expected_digest) == 64 and compare_digest(digest(manifest), expected_digest),
            "bank digest mismatch")
    terminal = array(terminal_ids, "verified terminal IDs")
    for item in terminal:
        key(item)
    require(len(set(terminal)) == len(terminal) and set(terminal) <= set(ids), "invalid terminal IDs")
    done = set(terminal)
    return next((item for item in ids if item not in done), None)
