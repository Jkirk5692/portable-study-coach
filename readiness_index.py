"""Coverage-aware readiness evidence, not an exam-grade forecast."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from readiness import station, score, timestamp, accuracy, confidence_summary
from exam_evidence import reviewed_view
from study_focus import reviewed_archives
from portable import encoded

RULE = "mapped-evidence-stages-v1"
STAGE = {"unverified":0,"needs_repair":0,"guess_only":0,
         "correct_unknown":1,"correct_unsure":2,"correct_sure":3,"retained":4}

def _base(a):
    if a["result"]!="correct": return "needs_repair"
    return {None:"correct_unknown","guess":"guess_only","unsure":"correct_unsure","sure":"correct_sure"}[a["confidence"]]

def _skill(rows, delay, archives):
    # Untimed archive can establish only low-confidence evidence. It cannot
    # override a dated independent response or prove delayed retention.
    if not rows:
        if not archives: return "unverified"
        return "needs_repair" if any(a["result"]!="correct" for a in archives) else "correct_unknown"
    stage="unverified"; seen=set(); prior=[]
    for a in sorted(rows,key=lambda a:timestamp(a["at"])):
        b=_base(a); family=a["case_family"]
        if family in seen:
            # Same cue cannot increase evidence; contradictory response can lower.
            if b!="correct_sure" and STAGE[b]<=STAGE[stage]: stage=b
        elif b=="correct_sure":
            if stage=="retained": pass
            elif (a["kind"]=="retest" and prior and
                  timestamp(a["at"])-timestamp(prior[-1]["at"])>=delay and
                  any(p["case_family"]!=family and p["result"]=="correct" and
                      p["confidence"] in ("sure","unsure") for p in prior)):
                stage="retained"
            else: stage=b
        else: stage=b
        seen.add(family); prior.append(a)
    return stage

def _pct(n,d):
    return round(float(100*n/d),2) if d else None

def evaluate(blueprint, inventory, archive_rows=None):
    """Review gate first; one stage per skill. Equal shares inside a weighted
    section are a disclosed modeling assumption, not inferred exam item counts.
    """
    archives=[] if archive_rows is None else archive_rows
    sections, skillmap, delay, _, _=station(blueprint)
    view, historical, excluded=reviewed_view(blueprint,inventory)
    verified=score(blueprint,view)  # strict chronology/identity checks
    _, untimed, archive_excluded=reviewed_archives(blueprint,inventory,archives)
    by=defaultdict(list); old=defaultdict(list)
    for a in view["attempts"]: by[a["skill"]].append(a)
    for a in untimed: old[a["skill"]].append(a)
    weights={}
    for _,(points,skills) in sections.items():
        for skill in skills:
            weights[skill]=Fraction(points,len(skills)) if points is not None else Fraction(1)
    stages={k:_skill(by[k],delay,old[k]) for k in skillmap}
    counts=Counter(stages.values())
    mapped=sum(weights.values(),Fraction(0))
    total=Fraction(blueprint["total_points"]) if blueprint["total_points"] is not None else mapped
    tested=sum((w for k,w in weights.items() if by[k] or old[k]),Fraction(0))
    retained=sum((w for k,w in weights.items() if stages[k]=="retained"),Fraction(0))
    earned=sum((w*Fraction(STAGE[stages[k]],4) for k,w in weights.items()),Fraction(0))
    scope=verified["calibration"]["coverage"]["scope_status"]
    eligible=view["attempts"]+untimed
    idx=_pct(earned,mapped) if eligible else None
    complete=scope=="complete" and inventory["history_complete"]
    parts=[]
    for section,(_,skills) in sections.items():
        sw=sum((weights[k] for k in skills),Fraction(0))
        st=sum((weights[k] for k in skills if by[k] or old[k]),Fraction(0))
        en=sum((weights[k]*Fraction(STAGE[stages[k]],4) for k in skills),Fraction(0))
        parts.append({"section":section,"mapped_skills":len(skills),"tested_skills":sum(bool(by[k] or old[k]) for k in skills),
                      "retained_skills":sum(stages[k]=="retained" for k in skills),"evidence_index":_pct(en,sw) if st else None})
    return {"rule":RULE,"course":blueprint["course"],"revision":blueprint["revision"],"as_of":inventory["as_of"],
            "evidence_sha256":sha256(encoded({"blueprint":blueprint,"inventory":inventory,"archive_rows":archives})).hexdigest(),
            "weighting":"instructor_section_points_equal_mapped_skill_shares" if blueprint["total_points"] is not None else "equal_mapped_skill_weights",
            "scope_status":scope,"history_complete":inventory["history_complete"],
            "assessment_weight_mapped_percent":_pct(mapped,total) if blueprint["total_points"] is not None else None,
            "mapped_readiness_index":idx,"whole_exam_evidence_index":idx if complete else None,
            "tested_weight_percent_of_mapped":_pct(tested,mapped),"retained_weight_percent_of_mapped":_pct(retained,mapped),
            "mapped_skills":len(skillmap),"tested_skills":sum(bool(by[k] or old[k]) for k in skillmap),
            "retained_skills":counts["retained"],"stage_counts":dict(sorted(counts.items())),
            "qualified_accuracy":accuracy(eligible),"confidence":confidence_summary(eligible),
            "eligible_previous_revision":historical,"eligible_untimed_archives":len(untimed),
            "excluded":excluded,"archive_excluded":archive_excluded,"sections":parts,
            "note":"Verified evidence stages, not a grade or probability. Incomplete records make this a partial mapped-scope index."}
