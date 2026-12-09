"""Reviewed current-exam view of private historical attempts. No persistence or prediction."""
from collections import Counter
from copy import deepcopy
from readiness import (array, obj, key, require, station, score, timestamp, accuracy)

FLAGS = ("relevant", "source_equivalent", "key_valid", "independent",
         "format_matches", "discriminating", "reviewed")
FIELDS = ("course", "revision", "attempt", "locator", "target_skill",
          "target_source", "difficulty", "quality") 
ATTEMPT_FIELDS = ("attempt_id", "item_id", "skill", "case_family", "source",
                  "at", "kind", "result", "confidence")

def eligibility_reason(blueprint, skills, originals, first):
    a = first['attempt']
    q = first["quality"]
    reason = None
    if a["kind"] == "withdrawn": reason = "withdrawn"
    elif first["course"] != blueprint["course"] or not q["relevant"]: reason = "off_scope"
    elif not q["reviewed"] or not first["locator"] or first["difficulty"] == "unknown":
        reason = "unverified"
    elif not q["key_valid"]: reason = "invalid_key"
    elif not q["source_equivalent"]: reason = "source_not_verified"
    elif not q["independent"]: reason = "coached_or_not_independent"
    elif not q["format_matches"]: reason = "format_mismatch"
    elif first["difficulty"] == "foundation" or not q["discriminating"]:
        reason = "too_easy"
    elif (first["target_skill"] not in skills or
          first["target_source"] not in skills[first["target_skill"]][1]):
        reason = "unmapped"
    elif a["item_id"] in originals and (
            originals[a["item_id"]]["state"] != "available" or
            originals[a["item_id"]]["skill"] != first["target_skill"] or
            originals[a["item_id"]]["source"] != first["target_source"]):
        reason = "original_not_verified"
    return reason

def reviewed_view(blueprint, inventory):
    """Private normalized evidence; not for publication."""
    _, skills, _, _, originals = station(blueprint)
    obj(inventory, ("course", "revision", "as_of", "history_complete", "rows"), "exam inventory")
    require(inventory["course"] == blueprint["course"] and
            inventory["revision"] == blueprint["revision"], "wrong target exam")
    require(type(inventory["history_complete"]) is bool, "inventory completeness required")
    cutoff = timestamp(inventory["as_of"])
    rows = {}
    for r in array(inventory["rows"], "reviewed rows"):
        obj(r, FIELDS, "reviewed row")
        key(r["course"]); key(r["revision"])
        a = obj(r["attempt"], ATTEMPT_FIELDS, "historical attempt")
        for name in ("attempt_id", "item_id", "skill", "case_family", "source"):
            key(a[name])
        require(timestamp(a["at"]) <= cutoff, "future attempt")
        require(a["kind"] in ("first","retest","withdrawn"), "invalid attempt kind")
        if a["kind"] == "withdrawn":
            require(a["result"] is None and a["confidence"] is None, "invalid withdrawal")
        else:
            require(a["result"] in ("correct","incorrect") and
                    (a["confidence"] in ("sure","unsure","guess") or
                     (a["kind"] == "first" and a["confidence"] is None)), "invalid result or confidence")
        require(r["difficulty"] in ("foundation","applied","challenging","unknown"), "invalid difficulty")
        obj(r["quality"], FLAGS, "review flags")
        require(all(type(r["quality"][k]) is bool for k in FLAGS), "review flags must be booleans")
        require(type(r["locator"]) is str and len(r["locator"]) <= 512, "invalid source locator")
        for name in ("target_skill","target_source"):
            if r[name] is not None: key(r[name])
        aid = a["attempt_id"]
        require(aid not in rows or rows[aid] == r, "conflicting attempt identity")
        rows[aid] = deepcopy(r)
    # Choose original first observed attempt before the quality gate; never allow a
    # later correct answer to substitute for a rejected/missing first response.
    by_item = {}
    for r in rows.values():
        a = r["attempt"]
        item = a["item_id"]
        group = by_item.setdefault(item, [])
        group.append(r)
    kept, excluded = [], Counter()
    historical = 0
    for group in by_item.values():
        group.sort(key=lambda r: timestamp(r["attempt"]["at"]))
        first = group[0]
        a = first["attempt"]
        require(len({timestamp(r["attempt"]["at"]) for r in group}) == len(group),
                "ambiguous item chronology")
        require(all((r["course"],r["revision"],r["attempt"]["skill"],r["attempt"]["source"],
                     r["attempt"]["case_family"],r["target_skill"],r["target_source"]) ==
                    (first["course"],first["revision"],a["skill"],a["source"],a["case_family"],
                     first["target_skill"],first["target_source"]) for r in group),
                "conflicting item mapping")
        require(all(r["attempt"]["kind"] == "retest" for r in group[1:]),
                "conflicting first attempt")
        excluded["same_item_repeat"] += len(group)-1
        reason = eligibility_reason(blueprint, skills, originals, first)
        if reason:
            excluded[reason] += 1
            continue
        # Preserve identity, result, confidence and date. Scope/source mapping is a
        # current-exam view only. Caller retains the untouched historical record.
        mapped = {**a, "skill": first["target_skill"], "source": first["target_source"]}
        kept.append(mapped)
        historical += first["revision"] != blueprint["revision"]
    normalized = {"course": blueprint["course"], "revision": blueprint["revision"],
                  "as_of": inventory["as_of"], "attempts": kept}
    return normalized, historical, dict(sorted((k,v) for k,v in excluded.items() if v))


def reconcile(blueprint, inventory):
    normalized, historical, excluded = reviewed_view(blueprint, inventory)
    kept = normalized["attempts"]
    report = score(blueprint, normalized)
    return {"exam_practice_accuracy": accuracy(kept),
            "eligible_historical": historical,
            "eligible_current": len(kept)-historical,
            "excluded": excluded,
            "history_complete": inventory["history_complete"],
            "qualified_evidence": report,
            "qualified_skill_ids": sorted({a["skill"] for a in kept}),
            "note": "Qualified observed practice, not a predicted grade. Historical practice accuracy is separate."}
