"""Offline final-prep evidence scoring. Never predicts a course or exam grade."""
import argparse
from collections import defaultdict
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re


class Invalid(ValueError):
    """Invalid or ambiguous blueprint/evidence."""


def require(condition, message):
    if not condition:
        raise Invalid(message)


def obj(x, keys, label, optional=()):
    require(type(x) is dict and set(keys) <= x.keys() <= set(keys) | set(optional),
            f"invalid {label} shape")
    return x


def array(x, label):
    require(type(x) is list, f"invalid {label} array")
    return x


def key(x):
    require(type(x) is str and re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", x),
            "invalid opaque identifier")
    return x


def timestamp(x):
    require(type(x) is str and "T" in x, "explicit timestamp required")
    value = datetime.fromisoformat(x)
    require(value.tzinfo is not None, "timestamp requires timezone")
    return value.astimezone(timezone.utc)


def count(x, label, lower=1, upper=10000):
    require(type(x) is int and lower <= x <= upper, f"invalid {label}")
    return x


def station(blueprint):
    obj(blueprint, ("course", "revision", "sources", "sections", "total_points",
                    "minimum_delay_minutes", "repair_limit"), "blueprint", optional=("originals", "scope_status"))
    require(blueprint.get("scope_status", "unknown") in ("complete", "partial", "unknown"),
            "invalid scope status")
    key(blueprint["course"])
    key(blueprint["revision"])
    delay = timedelta(minutes=count(blueprint["minimum_delay_minutes"], "delay", 1, 100000))
    limit = count(blueprint["repair_limit"], "repair limit", 1, 20)
    raw_sources = [key(v) for v in array(blueprint["sources"], "class sources")]
    sources = set(raw_sources)
    require(sources and len(sources) == len(raw_sources), "missing or duplicate class source")
    total = blueprint["total_points"]
    if total is not None:
        count(total, "total exam points")
    sections, skillmap = {}, {}
    for section in array(blueprint["sections"], "sections"):
        obj(section, ("id", "source", "points", "skills"), "section")
        ident, source = key(section["id"]), key(section["source"])
        require(source in sources and ident not in sections, "unknown source or duplicate section")
        points = section["points"]
        if total is not None:
            count(points, "section points")
        else:
            require(points is None, "unweighted blueprint cannot supply section points")
        skills = {}
        for skill in array(section["skills"], "skills"):
            obj(skill, ("id", "sources"), "skill", optional=("level",))
            sk = key(skill["id"])
            linked = [key(v) for v in array(skill["sources"], "skill sources")]
            require(linked and len(set(linked)) == len(linked) and set(linked) <= sources,
                    "unknown, missing or duplicate skill source")
            require(sk not in skillmap, "skill assigned more than once")
            skills[sk] = set(linked)
            level = skill.get("level", "final_review")
            require(level in ("final_review", "unit_followup"), "unknown skill level")
            skillmap[sk] = (ident, skills[sk], level)
        sections[ident] = (points, skills)
    require(sections and skillmap, "empty blueprint")
    if total is not None:
        require(sum(x[0] for x in sections.values()) == total,
                "section points must exactly reconcile; label residual explicitly")
    originals = {}
    for original in array(blueprint.get("originals", []), "original item inventory"):
        obj(original, ("id", "skill", "source", "state"), "original")
        oid, sk, source = [key(original[f]) for f in ("id", "skill", "source")]
        require(oid not in originals and sk in skillmap and source in skillmap[sk][1],
                "duplicate original or unapproved original skill/source")
        require(original["state"] in ("available", "missing_key", "unavailable"),
                "unknown original source state")
        originals[oid] = original
    return sections, skillmap, delay, limit, originals


def attempts_for(evidence, blueprint, skillmap, originals):
    obj(evidence, ("course", "revision", "as_of", "attempts"), "evidence")
    require(evidence["course"] == blueprint["course"] and
            evidence["revision"] == blueprint["revision"], "blueprint revision or course mismatch")
    as_of = timestamp(evidence["as_of"])
    events, item_links, item_attempts = {}, {}, defaultdict(list)
    for ev in array(evidence["attempts"], "attempts"):
        obj(ev, ("attempt_id", "item_id", "skill", "case_family", "source",
                 "at", "kind", "result", "confidence"), "attempt")
        aid, item, skill, family, source = [key(ev[field]) for field in
            ("attempt_id", "item_id", "skill", "case_family", "source")]
        at = timestamp(ev["at"])
        require(at <= as_of, "attempt occurs after as_of")
        kind = ev["kind"]
        require(kind in ("first", "retest", "withdrawn"), "unknown attempt kind")
        require(skill in skillmap and source in skillmap[skill][1],
                "unknown or unapproved skill source")
        if item in originals:
            original = originals[item]
            require(skill == original["skill"] and source == original["source"],
                    "original practice item remapped")
            require(original["state"] == "available" or kind == "withdrawn",
                    "original scored without a verified source and key")
        if kind == "withdrawn":
            require(ev["result"] is None and ev["confidence"] is None,
                    "withdrawn attempts must be unscored")
        else:
            require(ev["result"] in ("correct", "incorrect") and
                    (ev["confidence"] in ("sure", "unsure", "guess") or
                     (kind == "first" and ev["confidence"] is None)),
                    "unknown result or confidence")
        normalized = {**ev, "at": at}
        if aid in events:
            require(events[aid] == normalized, "attempt ID has conflicting evidence")
            continue
        events[aid] = normalized
        if kind == "withdrawn":
            continue
        item_link = (skill, family, source)
        require(item_links.setdefault(item, item_link) == item_link,
                "item remapped across skills, families or sources")
        item_attempts[item].append(normalized)
    # Same-item repetitions never add accuracy, coverage, or independent evidence.
    by_skill = defaultdict(list)
    for group in item_attempts.values():
        group.sort(key=lambda a: a["at"])
        require(len({a["at"] for a in group}) == len(group), "ambiguous item chronology")
        # 'first' means first exposure to the skill or first-exposure practice;
        # a retest uses a novel item to establish independent evidence.
        require(group[0]["item_id"] not in originals or group[0]["kind"] == "first",
                "original practice requires a first-attempt record")
        require(all(a["kind"] == "retest" for a in group[1:]),
                "more than one first attempt for item or first attempt out of order")
        by_skill[group[0]["skill"]].append(group[0])
    for group in by_skill.values():
        group.sort(key=lambda a: a["at"])
        require(len({a["at"] for a in group}) == len(group), "ambiguous skill chronology")
    return as_of, by_skill, item_attempts


def score(blueprint, evidence):
    sections, skillmap, delay, limit, originals = station(blueprint)
    as_of, by_skill, item_attempts = attempts_for(evidence, blueprint, skillmap, originals)
    summary, queue, confidence_flags = {}, [], {}
    ranks = {"spaced_repair": 0, "untested": 1, "independent_check": 2,
             "remediation_before_retry": 3}
    for skill, (section, _, level) in skillmap.items():
        group = by_skill[skill]
        latest = group[-1] if group else None
        if latest:
            confidence_flags[skill] = concern(latest)
        mastered = False
        if latest and latest["result"] == "correct" and latest["confidence"] == "sure":
            mastery_prior = any(a["result"] == "correct" and a["confidence"] in ("sure", "unsure")
                                and a["case_family"] != latest["case_family"]
                                for a in group[:-1])
            mastered = bool(mastery_prior and latest["kind"] == "retest"
                            and latest["at"] - group[-2]["at"] >= delay)
        summary[skill] = (bool(group), mastered)
        if mastered:
            continue
        # Carry repair debt until an independently spaced confident check confirms mastery.
        repairs = sum(a["result"] == "incorrect" or a["confidence"] == "guess" for a in group)
        if not latest:
            reason = "untested"
        elif repairs >= limit:
            reason = "remediation_before_retry"
        elif repairs:
            reason = "spaced_repair"
        else:
            reason = "independent_check"
        due = latest["at"] + delay if latest else None
        status = ("pause_for_review" if reason == "remediation_before_retry" else
                  "cooldown" if due is not None and due > as_of else "ready")
        phase = ("unit_followup" if level == "unit_followup" else
                 "final_review_repair" if latest else "uncovered_final_review")
        queue.append((status, section, skill, reason, phase, None))
    outputs = []
    firsts = [a for group in by_skill.values() for a in group if a["kind"] == "first"]
    for section, (points, skills) in sections.items():
        attempts = [a for a in firsts if a["skill"] in skills]
        outputs.append({"section": section, "exam_points": points, "skills": len(skills),
                        "tested_skills": sum(summary[s][0] for s in skills),
                        "mastered_skills": sum(summary[s][1] for s in skills),
                        "practice": accuracy(attempts)})
    completed = gaps = 0
    for oid, original in originals.items():
        skill = original["skill"]
        section = skillmap[skill][0]
        if original["state"] != "available":
            gaps += 1
            continue
        if any(a["kind"] == "first" for a in item_attempts.get(oid, [])):
            completed += 1
            continue
        queue.append(("ready", section, skill, "original_practice", "instructor_original", oid))

    order = {"ready": 0, "cooldown": 1, "pause_for_review": 2}
    phases = {"instructor_original": 0, "uncovered_final_review": 1,
              "final_review_repair": 2, "unit_followup": 3}
    queue.sort(key=lambda v: (order[v[0]], phases[v[4]],
                              0 if v[4] == "final_review_repair" and
                              confidence_flags.get(v[2]) == "confidently_wrong" else 1,
                              -(sections[v[1]][0] or 0),
                              ranks.get(v[3], 0), v[1], v[2], v[5] or ""))
    report = {
        "metric": "practice evidence, not a predicted exam grade",
        "practice_first_attempts": accuracy(firsts),
        "skills": len(skillmap),
        "tested_skills": sum(t for t, _ in summary.values()),
        "confirmed_mastered_skills": sum(m for _, m in summary.values()),
        "sections": outputs,
        "first_attempt_confidence_unknown": sum(a["confidence"] is None for a in firsts),
        "original_practice": {"inventoried": len(originals), "available": len(originals) - gaps,
                              "completed": completed, "source_gaps": gaps},
        "original_source_gaps": [{"original": oid, "skill": entry["skill"], "reason": entry["state"]}
                                 for oid, entry in sorted(originals.items())
                                 if entry["state"] != "available"],
        "next_queue": [{**{"section": sec, "skill": sk, "action": reason, "state": status,
                           "phase": phase}, **({"original": oid} if oid is not None else {})}
                       for status, sec, sk, reason, phase, oid in queue],
    }
    unique = [a for group in by_skill.values() for a in group]
    retests = [a for a in unique if a["kind"] == "retest"]
    changed_retests, other_retests = [], []
    for group in by_skill.values():
        seen_families = set()
        for a in group:
            family = a["case_family"]
            if a["kind"] == "retest":
                target = changed_retests if seen_families and family not in seen_families else other_retests
                target.append(a)
            seen_families.add(family)
    scope_status = blueprint.get("scope_status", "unknown")
    if any(not skills for _, skills in sections.values()):
        scope_status = "partial"
    report["calibration"] = {
        "distinct_item_accuracy": accuracy(unique),
        "first_exposure_accuracy": accuracy(firsts),
        "distinct_retest_item_accuracy": accuracy(retests),
        "changed_case_retest_accuracy": accuracy(changed_retests),
        "retest_without_verified_case_change_accuracy": accuracy(other_retests),
        "confidence": confidence_summary(unique),
        "coverage": {
            "mapped_skills": len(skillmap),
            "tested_skills": report["tested_skills"],
            "untested_skills": len(skillmap) - report["tested_skills"],
            "confirmed_mastered_skills": report["confirmed_mastered_skills"],
            "tested_not_confirmed": report["tested_skills"] - report["confirmed_mastered_skills"],
            "tested_percent_of_mapped": round(100 * report["tested_skills"] / len(skillmap), 2),
            "confirmed_percent_of_mapped": round(100 * report["confirmed_mastered_skills"] / len(skillmap), 2),
            "scope_status": scope_status,
            "unmapped_sections": sum(not skills for _, skills in sections.values()),
            "original_source_gaps": gaps,
        },
        "evidence_stage": (
            "calibrating" if not unique else
            "coverage_incomplete" if report["tested_skills"] < len(skillmap) else
            "retention_checks_remaining" if report["confirmed_mastered_skills"] < len(skillmap) else
            "mapped_skills_confirmed"
        ),
        "note": "Observed practice evidence; not an exam-grade or pass prediction.",
    }
    for row in report["sections"]:
        distinct = [a for a in unique if skillmap[a["skill"]][0] == row["section"]]
        row["distinct_item_accuracy"] = accuracy(distinct)
        row["confidence"] = confidence_summary(distinct)
    for row in report["next_queue"]:
        signal = confidence_flags.get(row["skill"])
        if signal and row["phase"] != "instructor_original":
            row["confidence_signal"] = signal
    if blueprint["total_points"] is not None:
        # Within-section skill coverage is explicitly not assumed proportional to exam items.
        report["blueprint_points"] = {
            "total": blueprint["total_points"],
            "section_point_values_with_any_tested_skill": sum(
                s["exam_points"] for s in outputs if s["tested_skills"]),
            "section_point_values_with_all_listed_skills_tested": sum(
                s["exam_points"] for s in outputs if s["skills"] and s["tested_skills"] == s["skills"]),
            "section_point_values_with_all_listed_skills_mastered": sum(
                s["exam_points"] for s in outputs if s["skills"] and s["mastered_skills"] == s["skills"]),
            "unmapped_section_points": sum(s["exam_points"] for s in outputs if not s["skills"]),
            "note": "section weights for prioritization; these are not points earned or percent ready",
        }
    return report


def concern(attempt):
    confidence = attempt["confidence"]
    if attempt["result"] == "incorrect":
        return "confidently_wrong" if confidence == "sure" else "incorrect"
    if confidence == "guess":
        return "correct_guess"
    if confidence == "unsure":
        return "correct_unsure"
    if confidence is None:
        return "unknown_confidence"
    return None


def confidence_summary(attempts):
    """Counts and observed accuracy by confidence; never invent missing confidence."""
    bins = {label: accuracy([a for a in attempts if a["confidence"] == value])
            for label, value in (("sure", "sure"), ("unsure", "unsure"),
                                 ("guess", "guess"), ("unknown", None))}
    return {
        "by_confidence": bins,
        "confidently_wrong": bins["sure"]["attempted"] - bins["sure"]["correct"],
        "correct_guesses": bins["guess"]["correct"],
        "correct_unsure": bins["unsure"]["correct"],
        "unknown_confidence": bins["unknown"]["attempted"],
    }


def accuracy(attempts):
    n = len(attempts)
    c = sum(a["result"] == "correct" for a in attempts)
    return {"correct": c, "attempted": n, "percent": round(c * 100 / n, 2) if n else None}


def no_duplicate_json(pairs):
    out = dict(pairs)
    require(len(pairs) == len(out), "duplicate JSON field")
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("blueprint", type=Path)
    parser.add_argument("evidence", type=Path)
    args = parser.parse_args(argv)
    try:
        inputs = [json.loads(p.read_text(encoding="utf-8"),
                             object_pairs_hook=no_duplicate_json)
                  for p in (args.blueprint, args.evidence)]
        print(json.dumps(score(*inputs), indent=2))
    except Invalid as exc:
        parser.exit(2, f"Invalid input: {exc}\n")
    except (ValueError, OverflowError, OSError, UnicodeError):
        parser.exit(2, "Could not read or parse input files.\n")


if __name__ == "__main__":
    main()
