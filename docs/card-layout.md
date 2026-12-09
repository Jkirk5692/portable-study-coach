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

## Compact cards — latest presentation contract

Keep two separate cards and circular green rings. On the readiness card, use the computed **Readiness evidence index** when available (label provisional if scope or history is incomplete), with small course labels and verified skills practiced/mapped and retained/mapped. Show raw accuracy as a distinct small count/percentage, not the readiness ring's meaning. If there is no qualified evidence, show Calibrating, not a fabricated zero. Show only the essential block progress and one short incomplete-evidence note. Put detailed exclusions, confidence calibration and history audit in the post-block review, not on every question. Do not silently substitute accuracy for readiness.

Question header: familiar class name, question number, exact source deck/page/slide/timestamp, Difficulty: Basic/Moderate/Hard, and Class original or AI-generated. For AI-generated items also show a brief neutral “Based on” line naming the actual selection basis (e.g., current final-review emphasis, verified unit weight, earlier missed skill, or spaced independent check). Do not repeat professor names, display internal IDs, use unexplained abbreviations, disclose the key, or include a hint that reveals the correct answer. Specific content clues that would give away the answer belong in feedback after commitment. If no actual hint or emphasis was verified, say source-based practice; never invent one.

After a valid answer selection, all three confidence controls must use a clearly active green filled background, high-contrast text and full-size touch targets. Before a valid selection they are genuinely disabled with muted appearance. For native chat, use a supported primary button or pressable green surface with disabled state, not a grey secondary outline. Do not confuse confidence color with correctness. On confidence commit, freeze exact choices, advance locally, and reset controls for the next question. Last confidence sends the complete receipt once. Preserve choice order, no-answer-leak, exact-set multiple-response scoring and copyable partial/full recovery. Use plain text when host controls are unavailable. This presentation contract supersedes older visual wording while retaining scoring and first-attempt safeguards.


## Confidence control recovery (v1.9.1; highest-priority interaction contract)

**Function first, color second.** If a confidence control appears grey or does not respond after a valid answer selection, do not continue presenting broken controls, clear the block, or ask the learner to restart. Preserve the exact active manifest, ordered committed prefix, current selection, stable IDs, and prior feedback state. Offer typed answer + confidence for the same item immediately (e.g. B Sure, A,C Unsure); ask only for confidence when a valid selection is already known. If the prefix exists only in inaccessible client memory, request only the missing receipt/choices, never invent or silently discard them. Keep all previously verified attempts unchanged.

Use the host's supported standard buttons with explicit enabled/disabled state and a real click handler; do not use decorative surfaces or unsupported custom styles as a substitute. After selection, Sure, Unsure and Guess must be enabled and clearly active; prefer green where the host supports it, otherwise use its normal primary active style. Do not require a particular color for functionality. Before selection, disable confidence and explain “Choose an answer first.” Render choices and confidence from the same current controlled state. Maintain an authoritative synchronous event guard keyed by the exact current item ID; ignore stale events and double taps. Never use a stale captured selection or asynchronous state update to build the receipt. A valid confidence action commits once, advances locally, clears selection, and enables the next item; the final action includes its own answer in the single complete receipt. No keys, grade, or rationale in the unanswered client card. Preserve exact-set select-all behavior. An active color does not establish successful event delivery.

The portable confidence_controller.js and tests are a key-free reference state machine for supported hosts, not a patch to ChatGPT or another hosted app. The actual client must use its supported controls and test a safe synthetic selection/confidence action when needed; do not require a student to leave a working study flow to test. Checkpoint partial and completed local receipts for copy/recovery; restoration validates the exact ordered prefix against the original manifest. A local receipt is not a saved response. Do not automatically retry uncertain submission; reconcile actual saved records, then deliver only the missing committed answers. If the original UI cannot be repaired, continue the original block in text without revealing feedback early. A new repository version cannot remotely modify an already-rendered card. No new account, setup step, or issue-writing permission is required to keep studying.