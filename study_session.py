"""Portable, deterministic reference helpers. No AI calls, file discovery or storage."""
from collections.abc import Mapping
from fractions import Fraction

INTAKE = (
    ("goal", "What are you getting ready for?"),
    ("courses", "What classes or subjects do you want to study right now?"),
    ("deadline_priority", "When do you need to be ready? Which class matters most right now?"),
    ("sources", "Where are your notes or study questions?"),
    ("source_policy", "Should I stick to your class notes, or can I use other sources too?"),
    ("exam_format", "What will your test be like?"),
    ("prior_progress", "What have you already studied? What still feels hard?"),
    ("session_budget", "How many questions do you want to do, or how much time do you have?"),
    ("preferences", "How many questions per card would you like, and how would you like to study?"),
    ("tracking", "Where should I keep your progress?"),
)
KNOWN_FIELDS = {key for key, _ in INTAKE}
RESOLVED = {"verified", "stated", "defaulted"}
UNRESOLVED = {"unknown", "inaccessible", "conflict"}


def next_questions(findings, blockers, *, discovery_complete, limit=2):
    """Ask only unresolved blockers AFTER the assistant's authorized discovery.

    The calling AI determines findings and material blockers; this function
    does not search sources or grant permission. Defaults must be safe and
    must not turn unknown facts into evidence.
    """
    if not isinstance(findings, Mapping) or not set(findings) <= KNOWN_FIELDS:
        raise ValueError("Unknown intake field")
    if any(v not in RESOLVED | UNRESOLVED for v in findings.values()):
        raise ValueError("Unknown finding status")
    blockers = set(blockers)
    if not blockers <= KNOWN_FIELDS:
        raise ValueError("Unknown blocker")
    if type(limit) is not int or not 1 <= limit <= 2:
        raise ValueError("Ask at most two questions at once")
    if not discovery_complete:
        return {"status": "inspect_context", "questions": []}
    questions = [
        {"field": key, "question": question}
        for key, question in INTAKE
        if key in blockers and findings.get(key, "unknown") in UNRESOLVED
    ][:limit]
    return {"status": "ask" if questions else "ready", "questions": questions}


def course_ids(courses):
    """Validate 1–5 distinct, stable nonempty course IDs; maintain input order."""
    if not isinstance(courses, (list, tuple)) or not 1 <= len(courses) <= 5:
        raise ValueError("Select one to five active courses")
    if any(not isinstance(c, str) or not c.strip() or c != c.strip() for c in courses):
        raise ValueError("Course IDs must be nonempty strings")
    if len(set(courses)) != len(courses):
        raise ValueError("Duplicate course ID")
    return list(courses)


def _positive_int(value):
    return type(value) is int and value > 0


def allocation(courses, total, *, counts=None, priorities=None):
    """Allocate a session prospectively; never modify an attempt ledger.

    Explicit counts must cover every selected course and sum to total.
    Otherwise reserve one question per course and use largest remainders,
    equal by default. Optional positive integer priorities are supplied by
    the caller, not inferred exam weights. Tie order is course order.
    """
    ids = course_ids(courses)
    if not _positive_int(total) or total < len(ids):
        raise ValueError("Target must allow at least one question per active course")
    if counts is not None:
        if priorities is not None:
            raise ValueError("Use explicit counts or priorities, not both")
        if not isinstance(counts, Mapping) or set(counts) != set(ids):
            raise ValueError("Counts must match active courses")
        if any(not _positive_int(counts[c]) for c in ids) or sum(counts.values()) != total:
            raise ValueError("Counts must be positive and sum to target")
        return {c: counts[c] for c in ids}
    if priorities is None:
        priorities = {c: 1 for c in ids}
    if not isinstance(priorities, Mapping) or set(priorities) != set(ids):
        raise ValueError("Priorities must match active courses")
    if any(not _positive_int(priorities[c]) for c in ids):
        raise ValueError("Priorities must be positive integers")
    remaining = total - len(ids)
    denominator = sum(priorities.values())
    quotas = {c: Fraction(remaining * priorities[c], denominator) for c in ids}
    plan = {c: 1 + int(quotas[c]) for c in ids}
    order = sorted(ids, key=lambda c: -(quotas[c] - int(quotas[c])))
    for c in order[: total - sum(plan.values())]:
        plan[c] += 1
    return plan


def readiness_rows(courses, totals=None, *, narrow=False):
    """Return layout rows; missing evidence is Calibrating, not fabricated 0%."""
    ids = course_ids(courses)
    if totals is None:
        totals = {}
    if not isinstance(totals, Mapping):
        raise ValueError("Totals must be a mapping")
    cells = []
    for c in ids:
        pair = totals.get(c)
        if pair is None:
            cell = {"course": c, "correct": None, "scored": None, "percent": None}
        else:
            if not isinstance(pair, (tuple, list)) or len(pair) != 2:
                raise ValueError("Totals must be correct/scored pairs")
            correct, scored = pair
            if type(correct) is not int or type(scored) is not int or not 0 <= correct <= scored:
                raise ValueError("Invalid totals")
            percent = (200 * correct + scored) // (2 * scored) if scored else None
            cell = {"course": c, "correct": correct, "scored": scored, "percent": percent}
        cell["label"] = "Calibrating" if cell["percent"] is None else str(cell["percent"]) + "%"
        cells.append(cell)
    width = 1 if narrow else 2
    return [cells[i:i + width] for i in range(0, len(cells), width)]


MAX_BLOCK_SIZE = 25

def block_plan(remaining, preferred=None, *, rapid=False):
    """Choose only prospective block lengths. A pending block is not changed."""
    if type(remaining) is not int or remaining < 0:
        raise ValueError("Remaining questions must be a nonnegative integer")
    if preferred is None:
        preferred = 10 if rapid else 1
    if type(preferred) is not int or preferred < 1:
        raise ValueError("Questions per card must be a positive integer")
    size = min(preferred, MAX_BLOCK_SIZE)
    full, tail = divmod(remaining, size)
    return {"preferred": preferred, "supported": size,
            "split_large_request": preferred > MAX_BLOCK_SIZE,
            "blocks": [size] * full + ([tail] if tail else [])}
