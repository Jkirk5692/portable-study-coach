"""Freeze and evaluate private exam snapshots without retrospective score rewriting."""
from hashlib import sha256
from hmac import compare_digest
from itertools import combinations
from statistics import mean
from math import isfinite
from readiness import obj, key, require, timestamp, array
from portable import encoded

def freeze(exam_id, exam_at, report, *, captured_at, practice=None, comparable_group=None):
    key(exam_id)
    if comparable_group is not None: key(comparable_group)
    h=report['input_sha256']
    require(type(h) is str and len(h)==64 and all(c in '0123456789abcdef' for c in h),'invalid input digest')
    require(timestamp(report["as_of"])<=timestamp(captured_at)<timestamp(exam_at),
            "snapshot must precede exam")
    # No question text, keys or raw learner responses in this summary.
    fields=("policy","course","revision","as_of","input_sha256","readiness_index","status","scope_status",
            "history_complete","weight_basis","qualified_accuracy","archive_accuracy","coverage",
            "confidence","sections","excluded_timed","excluded_archive")
    summary={k:report[k] for k in fields}
    if practice is not None:
        obj(practice,("correct","scored"),"historical practice")
        c,n=practice["correct"],practice["scored"]
        require(type(c) is int and type(n) is int and 0<=c<=n,"invalid practice counts")
        practice={"correct":c,"scored":n}
    body={"version":2,"exam_id":exam_id,"exam_at":exam_at,"captured_at":captured_at,
          "comparable_group":comparable_group,
          "report":summary,"practice":practice}
    return {"body":body,"sha256":sha256(encoded(body)).hexdigest()}

def compare(snapshot,outcome):
    obj(snapshot,("body","sha256"),"frozen snapshot")
    b=snapshot["body"]; digest=snapshot["sha256"]
    require(type(digest) is str and digest.isascii() and compare_digest(digest,sha256(encoded(b)).hexdigest()),
            "snapshot changed")
    obj(b,("version","exam_id","exam_at","captured_at","report","practice"),"snapshot body",optional=("comparable_group",))
    require(type(b["version"]) is int and b["version"] in (1,2),"invalid snapshot version")
    if b["version"]==2:
        require("comparable_group" in b,"missing comparison group field")
        if b["comparable_group"] is not None: key(b["comparable_group"])
        h=b["report"]["input_sha256"]
        require(type(h) is str and len(h)==64 and all(c in "0123456789abcdef" for c in h),"invalid input digest")
    require(timestamp(b["report"]["as_of"])<=timestamp(b["captured_at"]),"evidence after snapshot")
    obj(outcome,("exam_id","verified_at","earned","possible","source"),"exam result")
    require(outcome["exam_id"]==b["exam_id"] and timestamp(b["captured_at"])<timestamp(b["exam_at"])<=timestamp(outcome["verified_at"]),
            "result must be verified after matching exam")
    require(type(outcome["source"]) is str and outcome["source"].strip(),"verified result source required")
    e,p=outcome["earned"],outcome["possible"]
    require(type(e) in (int,float) and type(p) in (int,float) and isfinite(e) and isfinite(p) and p>0 and 0<=e<=p,"invalid exam points")
    actual=round(100*e/p,2)
    q=b["report"]["qualified_accuracy"]["percent"]
    practice=b["practice"]
    raw=100*practice["correct"]/practice["scored"] if practice and practice["scored"] else None
    return {"exam_id":b["exam_id"],"policy":b["report"]["policy"],"exam_percent":actual,
            "readiness_index":b["report"]["readiness_index"],
            "comparable":b["report"]["status"]=="reviewed" and b["report"]["scope_status"]=="complete" and b["report"]["history_complete"] is True and b.get("comparable_group") is not None,
            "comparable_group":b.get("comparable_group"),
            "captured_at":b["captured_at"],"verified_at":outcome["verified_at"],
            "qualified_accuracy":q,
            "qualified_accuracy_error_pp":round(q-actual,2) if q is not None else None,
            "historical_accuracy_error_pp":round(raw-actual,2) if raw is not None else None,
            "note":"Accuracy comparisons are descriptive; readiness index is not a grade prediction."}

def audit_history(pairs):
    results=[]; seen=set()
    for row in array(pairs,"exam history"):
        obj(row,("snapshot","outcome"),"history row")
        r=compare(row["snapshot"],row["outcome"])
        require(r["exam_id"] not in seen,"duplicate exam outcome")
        seen.add(r["exam_id"]); results.append(r)
    keys=sorted({(r["policy"],r["comparable_group"] or "") for r in results})
    groups=[]
    for policy,group_id in keys:
        group=[r for r in results if r["policy"]==policy and (r["comparable_group"] or "")==group_id and r["comparable"] and r["readiness_index"] is not None and r["qualified_accuracy"] is not None]
        concordant=discordant=ties=0
        for a,b in combinations(group,2):
            sign=(a["readiness_index"]-b["readiness_index"])*(a["exam_percent"]-b["exam_percent"])
            concordant+=sign>0; discordant+=sign<0; ties+=sign==0
        errors=[]
        for r in sorted(group,key=lambda x:(timestamp(x["captured_at"]),x["exam_id"])):
            earlier=[x for x in group if timestamp(x["verified_at"])<timestamp(r["captured_at"])]
            if len(earlier)<5: continue
            actual=r["exam_percent"]
            baseline=mean(x["exam_percent"] for x in earlier)
            def adjust(field):
                bias=mean(x["exam_percent"]-x[field] for x in earlier)
                return max(0,min(100,r[field]+bias))
            errors.append((abs(baseline-actual),abs(adjust("qualified_accuracy")-actual),abs(adjust("readiness_index")-actual)))
        metrics={k:round(mean(x[i] for x in errors),3) if errors else None for i,k in enumerate(("prior_outcome_mean_mae","adjusted_accuracy_mae","adjusted_index_mae"))}
        candidate=len(errors)>=3 and metrics["adjusted_index_mae"]<min(metrics["prior_outcome_mean_mae"],metrics["adjusted_accuracy_mae"])
        groups.append({"policy":policy,"comparable_group":group_id or None,"comparable_exams":len(group),
                       "rank_agreement":round(concordant/(concordant+discordant),3) if len(group)>=5 and concordant+discordant else None,
                       "ties":ties,"held_out_checks":len(errors),**metrics,
                       "status":"candidate_for_review" if candidate else "descriptive_only" if len(group)>=5 else "insufficient_history"})
    return {"exams":len(results),"comparisons":results,"policy_groups":groups,
            "note":"Only explicitly comparable complete snapshots, same policy, and outcomes available before the later snapshot enter candidate comparisons. No automatic weight fitting or production grade prediction."}
