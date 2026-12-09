"""Private-input prospective calibration audit; no deployed grade predictor."""
from collections import defaultdict
from math import isfinite
from statistics import mean
from readiness import array,obj,key,require,timestamp

MIN_TRAIN=5
MIN_CHECKS=3
FIELDS=("exam_id","group","rule","captured_at","exam_at","evidence_sha256",
        "scope_complete","history_complete","index","qualified_accuracy","coverage","retention","outcome")

def _pct(x):
    require(type(x) in (int,float) and isfinite(x) and 0<=x<=100,"invalid percent")

def audit(rows):
    groups=defaultdict(list); ids=set(); pending=0
    for r in array(rows,"exam snapshots"):
        obj(r,FIELDS,"exam snapshot")
        for k in ("exam_id","group","rule"): key(r[k])
        require(r["exam_id"] not in ids,"duplicate exam snapshot"); ids.add(r["exam_id"])
        captured,exam=timestamp(r["captured_at"]),timestamp(r["exam_at"])
        require(captured<exam,"snapshot must predate exam")
        h=r["evidence_sha256"]
        require(type(h) is str and len(h)==64 and all(c in "0123456789abcdef" for c in h),"invalid evidence digest")
        require(type(r["scope_complete"]) is bool and type(r["history_complete"]) is bool,"explicit completeness required")
        for k in ("index","qualified_accuracy","coverage","retention"):
            if r[k] is not None: _pct(r[k])
        o=r["outcome"]
        if o is None: pending+=1; continue
        obj(o,("earned","possible","verified_at","verified"),"exam outcome")
        available=timestamp(o["verified_at"])
        require(o["verified"] is True and available>=exam,"outcome not verified after exam")
        e,p=o["earned"],o["possible"]
        require(type(e) in (int,float) and type(p) in (int,float) and isfinite(e) and isfinite(p) and p>0 and 0<=e<=p,"invalid exam points")
        if r["scope_complete"] and r["history_complete"] and all(r[k] is not None for k in ("index","qualified_accuracy","coverage","retention")):
            groups[(r["group"],r["rule"])].append((r,captured,100*e/p,available))
    reports=[]
    for (group,rule), entries in sorted(groups.items()):
        entries.sort(key=lambda x:(x[1],x[0]["exam_id"]))
        errors=[]
        for r,at,actual,_ in entries:
            training=[(p,y) for p,_,y,available in entries if available<at]
            if len(training)<MIN_TRAIN: continue
            baseline=mean(y for p,y in training)
            def adjusted(field):
                bias=mean(y-p[field] for p,y in training)
                return max(0,min(100,r[field]+bias))
            errors.append((abs(baseline-actual),abs(adjusted("qualified_accuracy")-actual),abs(adjusted("index")-actual)))
        measures={k:round(mean(x[i] for x in errors),3) if errors else None
                  for i,k in enumerate(("prior_outcome_mean_mae","adjusted_accuracy_mae","adjusted_index_mae"))}
        supported=(len(errors)>=MIN_CHECKS and measures["adjusted_index_mae"]<min(measures["prior_outcome_mean_mae"],measures["adjusted_accuracy_mae"]))
        reports.append({"group":group,"rule":rule,"eligible_exams":len(entries),"held_out_checks":len(errors),**measures,
                        "status":"candidate_for_review" if supported else "insufficient_or_no_improvement"})
    return {"snapshots":len(ids),"pending_outcomes":pending,"groups":reports,"eligible_completed":sum(len(v) for v in groups.values()),
            "note":"Chronological candidate comparison only. No personal coefficients deployed and no grade prediction issued."}
