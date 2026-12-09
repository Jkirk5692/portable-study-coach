# Readiness calibration

The coach measures observed learning evidence, not an official exam-grade prediction. The approved circular readiness card is an accuracy display. Keep its meaning stable across sessions.

## What the reference engine calculates

| Metric | Calculation |
| --- | --- |
| Distinct-item accuracy (ring) | Correct / valid first response to each distinct item, including novel retest items once. Exact repeats, duplicates and withdrawn items are excluded. No denominator = Calibrating. |
| First-exposure accuracy | Correct / unique scored items marked first exposure; unchanged by later retests. This preserves the existing practice_first_attempts field. |
| Distinct retest-item accuracy | Correct / distinct scored retest items. Same-item repeats cannot add evidence. |
| Changed-case retest accuracy | Retests with a verified prior response on the same skill and a new recorded case family. Retests without this evidence are reported separately, not treated as verified transfer. Retest success is not automatically mastery. |
| Tested coverage | Distinct tested skills / all mapped skills; untested skills are explicitly counted. |
| Confirmed mastery | Mapped skills with a correct prior response on a different case family at Sure or Unsure and a subsequent correct/Sure explicitly delayed retest. A later miss or weak confidence removes current confirmation. |
| Confidence evidence | Correct/scored for Sure, Unsure, Guess and Unknown; counts of confidently wrong answers, correct guesses, correct Unsure answers and missing confidence. |
| Weighted scope | Sum of instructor-verified section point values with any tested skill, all mapped skills tested, or all mapped skills mastered; unmapped point values kept separate. These are scope markers, NOT points earned or weighted predicted grades. |
| Source gaps | Available/completed instructor originals, missing keys or inaccessible originals; unmapped scope and caller's verified scope status. |
| Repair priorities | Ready, cooldown and pause-for-review queue, original practice first, uncovered review breadth, then delayed repairs and follow-up. A confidently wrong response receives a concern flag and is prioritized within eligible repair phase without overriding released originals or scope. |

The optional blueprint field scope_status is one of complete, partial, unknown (default unknown). Set complete only after verifying that the entire current assessment scope is mapped. Empty/unmapped sections force effective partial status even when the supplied status says complete. Missing keys/inaccessible originals remain explicit gaps. Coverage and mastery ratios are only for mapped skills, not a guarantee of entire-course coverage. No fixed pass probability or arbitrary combined readiness score is produced.

## Show the result clearly

Keep the green ring as observed accuracy of the first response to each distinct, valid scored item (including a genuinely different retest item once). Do not change it into a guessed exam score. In detailed reports, separate original first-exposure accuracy from changed-case retest accuracy. Under each ring, when verified, show tested/mapped skills and confirmed mastered/mapped skills, label incomplete or unknown scope, and flag untested skills, correct guesses, correct-but-unsure answers, confidently wrong answers and missing confidence. Correct guesses count for accuracy but not mastery. Never count exact repeats, duplicate receipts or withdrawn items. Confirmed mastery requires distinct cases and an explicitly delayed correct/Sure retest; later contradictory evidence can revoke mastery. Do not promise readiness or a passing grade from one number.

A student who answers 9/10 correctly in one of ten mapped skills has 90% observed accuracy but only 1/10 skills tested. A student with no prior evidence starts Calibrating, not 0% readiness. A student with 10/10 mapped skills confirmed but unknown exam scope must still see “scope not verified.” Keep sample size beside each percentage.

The reference engine does not itself discover study files or validate an AI's source interpretation. The assistant must verify course sources, keys, first attempts and scope, keep actual records private, and honestly label chat-only tracking when no durable store exists. Do not replace existing student baselines with inferred totals. If historical metrics use a different denominator, reconcile or label them rather than silently changing the history.

## Learner-facing labels and refresh (v1.6.1)

Title the ring card Practice accuracy. Show correct/scored beside each course; report Skills practiced and Skills mastered separately only when the mapped scope and evidence are verified. Unknown coverage is not zero. Do not imply a newly installed scorer changes old scores by itself. After receiving a block, validate each item and reconcile prior saved attempts; update the same authorized private aggregate after readback. If historical raw evidence is incomplete, keep the declared verified subtotal and label unavailable metrics instead of reverse-engineering evidence from a score. Round the displayed accuracy; a new correct answer may leave the rounded percentage unchanged.
