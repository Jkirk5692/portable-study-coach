"""Freeze and evaluate private exam snapshots without retrospective score rewriting."""
from hashlib import sha256
from hmac import compare_digest
from itertools import combinations
from statistics import mean
from readiness import obj, key, require, timestamp, array
from portable import encoded

def freeze(exam_id, exam_at, report, *, captured_at, practice=None, group="unclassified", schedule_precision="exact"):
    key(group)
    require(schedule_precision in ("exact","date_only"),"invalid schedule precision")
    key(exam_id)
    require(timestamp(report["as_of"])<=timestamp(captured_at)<timestamp(exam_at),
            "snapshot must precede exam")
    # No question text, keys or raw learner responses in this summary.
    fields=("policy","course","revision","as_of","evidence_sha256","readiness_index","status","scope_status",
            "history_complete","weight_basis","qualified_accuracy","archive_accuracy","coverage",
            "confidence","sections","excluded_timed","excluded_archive")
    summary={k:report[k] for k in fields}
    if practice is not None:
        obj(practice,("correct","scored"),"historical practice")
        c,n=practice["correct"],practice["scored"]
        require(type(c) is int and type(n) is int and 0<=c<=n,"invalid practice counts")
        practice={"correct":c,"scored":n}
    body={"version":2,"exam_id":exam_id,"exam_at":exam_at,"captured_at":captured_at,"group":group,"schedule_precision":schedule_precision,
          "report":summary,"practice":practice}
    return {"body":body,"sha256":sha256(encoded(body)).hexdigest()}

def compare(snapshot,outcome):
    obj(snapshot,("body","sha256"),"frozen snapshot")
    b=snapshot["body"]; digest=snapshot["sha256"]
    require(type(digest) is str and digest.isascii() and compare_digest(digest,sha256(encoded(b)).hexdigest()),
            "snapshot changed")
    obj(b,("version","exam_id","exam_at","captured_at","report","practice"),"snapshot body",optional=("group","schedule_precision"))
    require(b["version"] in (1,2),"invalid snapshot version")
    if b["version"]==2:
        key(b["group"]); require(b["schedule_precision"] in ("exact","date_only"),"invalid schedule precision")
    obj(outcome,("exam_id","verified_at","earned","possible","source"),"exam result")
    require(outcome["exam_id"]==b["exam_id"] and timestamp(b["captured_at"])<timestamp(b["exam_at"])<=timestamp(outcome["verified_at"]),
            "result must be verified after matching exam")
    require(type(outcome["source"]) is str and outcome["source"].strip(),"verified result source required")
    e,p=outcome["earned"],outcome["possible"]
    require(type(e) in (int,float) and type(p) in (int,float) and p>0 and 0<=e<=p,"invalid exam points")
    actual=round(100*e/p,2)
    q=b["report"]["qualified_accuracy"]["percent"]
    practice=b["practice"]
    raw=100*practice["correct"]/practice["scored"] if practice and practice["scored"] else None
    return {"exam_id":b["exam_id"],"policy":b["report"]["policy"],"group":b.get("group","unclassified"),"exam_percent":actual,
            "readiness_index":b["report"]["readiness_index"],
            "comparable":b["report"]["status"]=="reviewed",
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
    policies=sorted({(r["policy"],r["group"]) for r in results})
    groups=[]
    for policy, cohort in policies:
        group=[r for r in results if r["policy"]==policy and r["group"]==cohort and cohort!="unclassified" and r["comparable"] and r["readiness_index"] is not None]
        concordant=discordant=ties=0
        for a,b in combinations(group,2):
            sign=(a["readiness_index"]-b["readiness_index"])*(a["exam_percent"]-b["exam_percent"])
            concordant+=sign>0; discordant+=sign<0; ties+=sign==0
        groups.append({"policy":policy,"group":cohort,"comparable_exams":len(group),
                       "rank_agreement":round(concordant/(concordant+discordant),3)
                           if len(group)>=5 and concordant+discordant else None,
                       "ties":ties,"status":"descriptive_only" if len(group)>=5 else "insufficient_history"})
    return {"exams":len(results),"comparisons":results,"policy_groups":groups,
            "note":"No automatic weight fitting. Freeze any proposed revision before a later exam and compare prospectively."}
