"""Criterion-referenced exam readiness: demonstrated evidence, never a grade prediction."""
from collections import defaultdict, Counter
from fractions import Fraction
from readiness import station, timestamp, confidence_summary, accuracy
from study_focus import merge_archives
from hashlib import sha256
from portable import encoded

POLICY = "criterion-evidence-v2"
LABELS = {0:"not_demonstrated",1:"tentative",2:"single_confident_case",
          3:"independent_transfer",4:"confirmed_retention"}

def skill_state(timed, archived, delay):
    """Only genuinely new case families can promote evidence; later errors demote.
    No inferred delay from an archive, client timestamp or a repeated case.
    """
    if not timed:
        if not archived: return 0,"untested"
        if any(a["result"]=="incorrect" for a in archived): return 0,"archive_repair"
        return 1,"archive_tentative"
    level, signal, families, support, previous = 0,"untested",set(),set(),None
    for a in sorted(timed,key=lambda x:timestamp(x["at"])):
        at=timestamp(a["at"]); fam=a["case_family"]; new=fam not in families
        families.add(fam)
        conf=a["confidence"]
        if a["result"]=="incorrect":
            level=0; support.clear()
            signal="confidently_wrong" if conf=="sure" else "needs_repair"
        elif conf!="sure":
            tentative=0 if conf=="guess" else 1
            level=min(level,tentative) if not new else tentative
            if conf=="unsure" and new: support.add(fam)
            elif conf in ("guess",None): support.clear()
            signal="correct_unsure" if conf=="unsure" else "correct_guess" if conf=="guess" else "unknown_confidence"
        elif new:
            independent=bool(support-{fam})
            level=4 if level==4 else 3 if independent else 2
            if independent and a["kind"]=="retest" and previous is not None and at-previous>=delay:
                level=4
            support.add(fam)
            signal=LABELS[level]
        else:
            # A correct replay cannot repair a prior miss, establish transfer,
            # or promote mastery. A retained level stays retained.
            signal=LABELS[level] if level>1 else "repeat_not_independent"
        previous=at
    return level,signal

def assess(blueprint, inventory, archives=None):
    """A repeatable weighted evidence-completion index from reviewed private inputs."""
    sections,skills,delay,_,_=station(blueprint)
    merged=merge_archives(blueprint,inventory,archives if archives is not None else [],include_details=True)
    timed=merged["timed"]["qualified_attempts"]
    archived=merged["qualified_archive"]
    by_t,by_a=defaultdict(list),defaultdict(list)
    for a in timed: by_t[a["skill"]].append(a)
    for a in archived: by_a[a["skill"]].append(a)
    weighted=blueprint["total_points"] is not None
    denominator=Fraction(blueprint["total_points"] if weighted else len(skills))
    total=Fraction(0); covered=Fraction(0); retained=Fraction(0); unknown=Fraction(0)
    out=[]; sec_rows=[]
    for sid,(points,mapped) in sections.items():
        mass=Fraction(points if weighted else len(mapped))
        value=Fraction(0); covered_sec=Fraction(0)
        if not mapped: unknown+=mass
        for sk in mapped:
            weight=mass/len(mapped)
            level,signal=skill_state(by_t[sk],by_a[sk],delay)
            seen=bool(by_t[sk] or by_a[sk])
            value+=weight*level/4
            covered_sec+=weight*int(seen)
            retained+=weight*int(level==4)
            if not seen: unknown+=weight
            out.append({"skill":sk,"section":sid,"level":level,"state":signal,
                        "tested":seen,"timed_items":len(by_t[sk]),"archive_items":len(by_a[sk]),
                        "weight_percent":round(float(weight/denominator*100),4)})
        total+=value; covered+=covered_sec
        sec_rows.append({"section":sid,"index":round(float(value/mass*100),2) if mass and mapped else None,
                         "tested_weight_percent":round(float(covered_sec/mass*100),2) if mass else None,
                         "mapped_skills":len(mapped)})
    scope=merged["timed"]["qualified_evidence"]["calibration"]["coverage"]["scope_status"]
    complete=inventory["history_complete"] and scope=="complete"
    n=merged["exam_practice_accuracy"]["attempted"]
    return {"policy":POLICY,"course":blueprint["course"],"revision":blueprint["revision"],
            "input_sha256":sha256(encoded({"blueprint":blueprint,"inventory":inventory,"archives":archives if archives is not None else []})).hexdigest(),
            "as_of":inventory["as_of"],"readiness_index":round(float(total/denominator*100),2) if n else None,
            "status":"calibrating" if not n else "reviewed" if complete else "provisional",
            "whole_exam_evidence_index":round(float(total/denominator*100),2) if n and complete else None,
            "scope_status":scope,"history_complete":inventory["history_complete"],
            "weight_basis":"verified section points; equal mapped decisions within section" if weighted else "equal mapped decisions; exam weights unknown",
            "qualified_accuracy":merged["exam_practice_accuracy"],
            "archive_accuracy":merged["archive_accuracy"],
            "eligible_timed":len(timed),"eligible_archived":len(archived),
            "excluded_timed":merged["timed"]["excluded"],"excluded_archive":merged["archive_excluded"],
            "coverage":{"mapped_skills":len(skills),"tested_skills":sum(x["tested"] for x in out),
                        "confirmed_retained_skills":sum(x["level"]==4 for x in out),
                        "tested_weight_percent":round(float(covered/denominator*100),2),
                        "retained_weight_percent":round(float(retained/denominator*100),2),
                        "unverified_weight_percent":round(float(unknown/denominator*100),2)},
            "confidence":confidence_summary(timed+archived),
            "sections":sec_rows,"skills":out,
            "note":"Evidence-completion rubric, not estimated exam grade or pass chance. Untested means unverified, not wrong."}
