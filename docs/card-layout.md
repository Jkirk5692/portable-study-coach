# Approved two-card layout — portable v1.3

![Dark-mode reconstructed snapshot](card-snapshot.svg)

The snapshot is a design reference with fictional course names and data, not a device screenshot or a claim of new-client testing.

- Two independent, naturally sized cards: readiness first, question second. Support 1–5 active classes without changing the approved design.
- Readiness: one centered ring for one class; two equal-width columns for two classes; two plus one centered for three; two by two for four; two by two plus one centered for five. On narrow displays wrap to one column without changing ring styling. Long course names wrap. Green (#22c55e) circular ring on neutral track, 100-unit reference box, radius 41, stroke 8, rounded cap; centered bold ~23-unit percentage. Bold course name and smaller correct/scored caption below. Divider and separately labeled session target/count and score. Do not swap rings for bars mid-session. Show Calibrating when no scored data. Only show mastery/coverage with verified evidence.
- Question: course/deck, difficulty and original/adapted format, exact source location and stable ID above prominent ~17 px stem. Four full-width rounded MCQ rows with bold A–D, ~15 px wrapped choice, neutral circle right, at least 46 px target height. Multiple-response only where course permits.
- Selection: neutral rows until choice; selected state uses subtle translucent green fill, 2 px green outline and checked circle. Selection alone gives no feedback. Honor dark/light theme and contrast; no clipped text or nested scrolling.
- Divider, instruction, three equally sized Sure / Unsure / Guess controls. Disable until valid selection. On confidence, lock and submit the selected IDs and confidence once. Keep key and rationale off the learner-facing card. If client cannot submit, typed answer plus confidence is equivalent.
- After commitment: correct/incorrect, decisive clue, closest distractor, source, missing/extra for SATA; preserve original first answer; then display next question with same layout. Verify receipt independently of visual completion. No grade or tracker save claims before evidence.

Acceptance: show two independent cards, rings not bars; exactly four single-answer options; correct source, difficulty and format; confidence disabled before choice, no precommit answer reveal; no duplicate grading; exact-set SATA; session score separate from cumulative and mastery; typed fallback when controls fail.

This repository supplies a visual specification and a conversational prompt, not platform-specific interactive widget implementation. The offline code supplies a trusted-process reference, not a complete client/server product.

## Cross-client fallback

The text-only version has the same two sections: readiness (one labeled verified score per active course, or Calibrating), then one question and the instruction to type a choice plus Sure / Unsure / Guess. Do not promise an interactive widget on another AI. Preserve all course ledgers when active course count changes, and keep session target/allocation separate from cumulative accuracy.

## Layout approval

The maintainer approved the interactive two-card demonstration on 2026-12-09. This version preserves its structure: circular readiness rings, distinct session score, four full-width options, green selection, three confidence controls, and feedback only after commitment. Update the content and metrics without changing the layout. The demonstration used fictional scores and local feedback; the recipient's actual ChatGPT client and any durable record writes remain unverified. A live study question must submit the committed selection and confidence into the chat for grading, rather than relying on a local demonstration.

## Readiness calibration

Keep the green ring as observed accuracy of the first response to each distinct, valid scored item (including a genuinely different retest item once). Do not change it into a guessed exam score. In detailed reports, separate original first-exposure accuracy from changed-case retest accuracy. Under each ring, when verified, show tested/mapped skills and confirmed mastered/mapped skills, label incomplete or unknown scope, and flag untested skills, correct guesses, correct-but-unsure answers, confidently wrong answers and missing confidence. Correct guesses count for accuracy but not mastery. Never count exact repeats, duplicate receipts or withdrawn items. Confirmed mastery requires distinct cases and an explicitly delayed correct/Sure retest; later contradictory evidence can revoke mastery. Do not promise readiness or a passing grade from one number.

## Rapid-block variation (v1.6.0)

Keep the approved two-card design. The question card gains a small question-number indicator and a local index into the preverified block. On each valid confidence tap, freeze that answer, reset selection and advance without a chat request. Only the final confidence tap sends the complete ordered receipt. Do not preload keys or explanations. Readiness rings remain verified pre-block figures until the server validates and records the responses. If the block fails to send, show the receipt for recovery; do not automatically resend or replay saved attempts. The student may opt to return to the original one-at-a-time drill. See [rapid mode](RAPID-BLOCKS.md).

## Plain-language cards (v1.6.1)

Keep technical fields for tracking and validation, but use meaningful learner-facing labels. This rule governs presentation only; it does not change question IDs, formats, source verification, keys, difficulty ratings, or scoring.

- Use the course's familiar name. Show "Choose one answer" for standard multiple choice and "Select all that apply" for multiple response, rather than MCQ, SATA, or internal format codes.
- Display "Difficulty: Basic" (recall/recognition), "Difficulty: Moderate" (apply knowledge to a situation), or "Difficulty: Hard" (integrate multiple cues or discriminate close alternatives). Keep the existing Foundation/Applied/Challenging classifications internally.
- Use "Instructor's question" only for an actual verified original; otherwise use "Practice question" for an authored or adapted item. Retain exact source and slide/page/timestamp. Do not reveal the answer through a topic label.
- Keep stable IDs in the receipt/manifest or copyable diagnostics rather than cluttering the question header. Preserve confidence controls and one-at-a-time display within rapid blocks.
- Label the green rings "Practice accuracy", not a predicted exam score. Show the verified correct/scored count. Label breadth "Skills practiced" and delayed confirmed mastery "Skills mastered" only with verified denominators; otherwise state "Coverage not verified" or "Mastery not verified" once, unobtrusively. Do not manufacture a composite readiness percentage.
- The block progress count is answered, not graded or saved. Update accuracy and evidence only after real receipt reconciliation and readback; preserve any active block when changing presentation. A label-only upgrade does not itself change a score.

## Approved rapid card and post-quiz feedback

Use [the fictional workflow snapshot](rapid-workflow-snapshot.svg). The progress counter is answered/selected block size, and the final confidence tap submits the full receipt. Keep the same card hierarchy, plain-language labels and score rings. The approved feedback reports overall, course and confidence counts and concise source-linked correction cards. One-question drill mode remains available. Do not claim a reconstructed SVG is a screenshot of a particular device.

## Readiness beyond accuracy

Keep the approved rings as actual historical Practice accuracy. Add a compact separate Readiness evidence row with policy, provisional status if necessary, qualified correct/scored, skills practiced and retained. Never substitute a qualified score based on a small reviewed subset for an established historical accuracy ring. No additional decorative labels.
