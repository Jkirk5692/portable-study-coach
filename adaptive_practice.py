"""Deterministic candidate prioritization, not exam prediction or automated retrieval."""
from readiness import array, obj, key, require, timestamp
from collections import Counter
from study_session import MAX_BLOCK_SIZE

STATES = {"untested": 5, "wrong_sure": 9, "wrong_unsure": 8,
          "wrong_guess": 8, "correct_guess": 7, "correct_unsure": 6,
          "correct_unknown": 4, "correct_sure": 2, "mastered": 0,
          "history_unknown": 3}

def choose(candidates, budgets, *, as_of, repair_caps=None):
    """Candidates are caller-verified distinct decisions, in-scope and keyed.
    Weight/strength are verified source-derived priority inputs, not probabilities.
    Due applies to any sampled decision. Novelty is reviewed, not inferred from IDs.
    """
    cutoff = timestamp(as_of)
    require(type(budgets) is dict and 1 <= len(budgets) <= 5, "invalid course budgets")
    for course, n in budgets.items():
        key(course)
        require(type(n) is int and 0 <= n <= MAX_BLOCK_SIZE, "invalid course count")
    require(1 <= sum(budgets.values()) <= MAX_BLOCK_SIZE, "invalid block total")
    caps = repair_caps if repair_caps is not None else {
        c: (n+1)//2 for c,n in budgets.items()}
    require(type(caps) is dict and set(caps)==set(budgets), "invalid repair caps")
    for c,n in caps.items():
        require(type(n) is int and 0 <= n <= budgets[c], "invalid repair cap")
    pool = []
    ids = set()
    for r in array(candidates, "candidates"):
        obj(r, ("id","course","decision","family","state","emphasis","weight",
                "verified","novel","due_at","original"), "candidate")
        for k in ("id","course","decision","family"): key(r[k])
        require(r["id"] not in ids, "duplicate candidate")
        ids.add(r["id"])
        require(r["state"] in STATES, "invalid learner state")
        for k in ("verified","novel","original"):
            require(type(r[k]) is bool, "invalid review flag")
        for k in ("emphasis","weight"):
            require(type(r[k]) is int and 0 <= r[k] <= 100, "invalid source priority")
        due = timestamp(r["due_at"]) if r["due_at"] is not None else None
        if r["course"] not in budgets or not r["verified"] or not r["novel"]:
            continue
        if due is not None and due > cutoff: continue
        if r["state"] not in ("untested","history_unknown") and due is None: continue
        pool.append(r)
    # Source priority and learner state are distinct dimensions; no claimed
    # probabilistic optimum. Prioritize verified originals within a similar lane.
    def rank(r):
        return (-(STATES[r["state"]]*10 + r["emphasis"] + r["weight"]),
                not r["original"], r["id"])
    pool.sort(key=rank)
    out=[]; decisions=set(); families=set(); used=Counter(); repairs=Counter()
    def repair(r):
        return r["state"].startswith("wrong_") or r["state"] in (
            "correct_guess","correct_unsure","correct_unknown")
    def add(r, respect_cap=True):
        c=r["course"]; d=(c,r["decision"]); f=(c,r["family"])
        if used[c]>=budgets[c] or d in decisions or f in families: return
        if respect_cap and repair(r) and repairs[c]>=caps[c]: return
        if r["state"]=="mastered": return
        out.append(r["id"]); decisions.add(d); families.add(f); used[c]+=1
        repairs[c]+=int(repair(r))
    for r in pool: add(r)
    # If coverage is unavailable, allow additional due repairs rather than
    # fabricate candidates; still respect all evidence and novelty gates.
    for r in pool: add(r, False)
    return {"selected":out,"gaps":{c:n-used[c] for c,n in budgets.items()},
            "repairs":dict(repairs),"note":"Heuristic planning only; no predicted exam grade."}
