"""Read-only archive reconciliation and deterministic study routing."""
from collections import Counter
from copy import deepcopy
from readiness import array, obj, key, require, station, accuracy, confidence_summary
from exam_evidence import reconcile, eligibility_reason, FLAGS

def reviewed_archives(blueprint, inventory, archive_rows):
    """Combine independently reviewed, untimed originals. Never invent a date.
    Caller canonicalizes known aliases before use; overlaps fail closed.
    """
    _, skills, _, _, originals = station(blueprint)
    timed = reconcile(blueprint, inventory)
    seen = {r["attempt"]["item_id"] for r in inventory["rows"]}
    archived, excluded = {}, Counter()
    for row in array(archive_rows, "archive rows"):
        obj(row, ("course","revision","item_id","locator","target_skill","target_source",
                  "difficulty","quality","result"), "archive row")
        for k in ("course","revision","item_id"): key(row[k])
        require(row["result"] in ("correct","incorrect"), "invalid archive result")
        require(row["difficulty"] in ("foundation","applied","challenging","unknown"), "invalid difficulty")
        require(type(row["locator"]) is str and len(row["locator"]) <= 512, "invalid locator")
        for k in ("target_skill","target_source"):
            if row[k] is not None: key(row[k])
        obj(row["quality"], FLAGS, "review flags")
        require(all(type(row["quality"][k]) is bool for k in FLAGS), "invalid review flag")
        i = row["item_id"]
        require(i not in seen, "archive overlaps timed item; reconcile aliases first")
        require(i not in archived or archived[i] == row, "conflicting archive identity")
        archived[i] = deepcopy(row)
    kept=[]
    for r in archived.values():
        a = {**r, "attempt":{"item_id":r["item_id"],"kind":"first"}}
        reason=eligibility_reason(blueprint, skills, originals, a)
        if reason: excluded[reason] += 1
        else: kept.append({"result":r["result"],"confidence":None,"skill":r["target_skill"]})
    return timed, kept, dict(excluded)

def merge_archives(blueprint, inventory, archive_rows):
    timed, kept, excluded = reviewed_archives(blueprint, inventory, archive_rows)
    _, skills, _, _, _ = station(blueprint)
    old=timed["exam_practice_accuracy"]
    n=old["attempted"]+len(kept)
    c=old["correct"]+sum(r["result"]=="correct" for r in kept)
    coverage=set(timed["qualified_skill_ids"])|{r["skill"] for r in kept}
    return {"exam_practice_accuracy":{"correct":c,"attempted":n,"percent":round(100*c/n,2) if n else None},
            "archive_accuracy":accuracy(kept),"archive_unknown_confidence":len(kept),
            "archive_excluded":dict(excluded),"timed":timed,
            "skills_practiced":len(coverage),"mapped_skills":len(skills),
            "confirmed_mastered_skills":timed["qualified_evidence"]["confirmed_mastered_skills"],
            "history_complete":inventory["history_complete"],
            "note":"Untimed archives inform accuracy and practiced skills, never delayed mastery."}

SIGNALS={"confidently_wrong":6,"incorrect":5,"untested":4,"correct_guess":3,
         "correct_unsure":2,"unknown_confidence":2,"correct_sure":1,"mastered":0}
STATES={"ready","cooldown","pause_for_review"}

def rank_focus(rows):
    """Rank reviewed decisions; explicit emphasis is caller-verified, not probability.
    Course/section budgets and actual new-case availability are enforced by caller.
    Never schedule cooldown, remediation-before-retry or a mastered decision as
    ordinary ready practice. Deduplicate by decision; report held lanes separately.
    """
    ready, held, seen = [], [], set()
    for row in array(rows, "focus rows"):
        obj(row, ("decision","section","emphasis","signal","state"), "focus row")
        d=key(row["decision"]); key(row["section"])
        require(d not in seen, "duplicate decision"); seen.add(d)
        require(type(row["emphasis"]) is int and 0<=row["emphasis"]<=100, "invalid emphasis")
        require(row["signal"] in SIGNALS and row["state"] in STATES, "invalid focus signal")
        if row["signal"]=="mastered" or row["state"]!="ready":
            held.append(deepcopy(row))
        else: ready.append(deepcopy(row))
    # A transparent bounded heuristic, not an optimized pass predictor.
    # Keep high-emphasis coverage and confident-miss repair in competition;
    # untested breadth should not be crowded out by endless repeated misses.
    ready.sort(key=lambda r:(-(r["emphasis"]+SIGNALS[r["signal"]]*3),
                            -SIGNALS[r["signal"]],r["decision"]))
    return {"ready":ready,"held":held,"note":"Heuristic routing; preserve rolling verified section budgets."}

def feedback_summary(rows):
    for r in array(rows, "feedback rows"):
        obj(r, ("result","confidence"), "feedback row")
        require(r["result"] in ("correct","incorrect") and
                r["confidence"] in ("sure","unsure","guess",None), "invalid feedback")
    return {"accuracy":accuracy(rows),"confidence":confidence_summary(rows)}
