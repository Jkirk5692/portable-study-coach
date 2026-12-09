# Question, confidence and receipt contract

**Question card:** version, stable item ID, blueprint revision, skills (represented by one assessed skill ID per receipt), case family, approved source ID and location, original/adapted, format, difficulty, stem, stable option IDs and text. Remove solution, correctness, confidence, and rationale before display. Parallel options and no giveaway metadata help keep the attempt blind.

**No feedback before the confidence event:** display → freeze selected option IDs → ask for Sure / Unsure / Guess without feedback → finalize outcome → release rationale. Four options for standard multiple choice; multiple-response uses exact-set scoring. Source-native alternatives may be marked as separate practice but are not implemented by the reference scorer. Missing confidence is unknown; a legacy first-attempt import may have null confidence but never counts as a confident retest. Invalid items are withdrawn unscored.

**Trust:** the reference code runs in a trusted process. Do not include the key or signing secret in learner-facing HTML, a shared JSON export, or the repo. The signed receipt binds the stable attempt ID, exact question hash, selected IDs, confidence, timestamps and practice outcome; use a fresh randomly generated secret (minimum 32 bytes). The tag detects tampering by anyone without the secret; it does not prove learner identity, provide confidentiality, or protect against a dishonest trusted process. An application needs authenticated sessions, authoritative timestamps, a durable one-time attempt record and a result import boundary. The reference has no database or UI.

**Readiness import:** verify receipt against its exact question revision; import only normalized course/revision-matched `evidence.json` attempts, never a reported correctness from the client. The offline engine validates evidence structure, uniqueness, sources, time order, and blueprint consistency, not receipt signatures by itself. Keep attempt accuracy, tested coverage and confirmed mastery distinct. A held or unverified card never supplies scored evidence. Independent case families and delayed confident evidence are required for mastery; a duplicate attempt is not new evidence.

## Active course and session planning

Use stable course identities and one to five active courses. Allocation and layout helpers in study_session.py are planning references; changing active classes or targets never changes the original attempt ledger. Keep per-course cumulative evidence separate from the session allocation. Missing totals are unknown; no verified denominator means Calibrating.

## Calibration compatibility

The original practice_first_attempts denominator remains first-exposure items. The additive calibration report separates unique-item accuracy (first response per distinct item), distinct retest-item accuracy, verified changed-case accuracy, retests without verified case change, confidence evidence, mapped coverage and mastery. scope_status is optional and defaults to unknown. No personal evidence is written by the reference engine, and no exam pass probability is inferred.

## Fixed bank continuity

bank_manifest.py checks exact ordered key-free card manifests and verifies a pinned SHA-256 digest before selecting the next item from caller-verified terminal IDs. The caller owns the trusted keys, source validation, attempts, and durable private storage. No real bank data is part of this repository.
