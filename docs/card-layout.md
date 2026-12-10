# Approved two-card layout — current presentation contract

**Default: immediate tutor mode.** Keep the learner's preferred logical block (1–25, default 10), one question visible. A valid choice plus Sure / Unsure / Guess commits that item once to trusted grading; immediately return Correct/Incorrect, correct answer, brief decisive source-based explanation and locator, then continue. At block/time boundary review every miss and uncertain success, group key misconceptions, use source-grounded diagrams or educational images when meaningful and supported, and schedule genuinely delayed changed-case repairs. A logical block need not be one local widget. Never preload keys for local feedback. Explicit closed-book exam/rapid mode alone withholds feedback until the final ordered receipt. Preserve existing manifests/prefixes and label any requested mode change. See [tutor feedback](TUTOR-FEEDBACK.md). Historical local rapid-mode instructions below describe the explicitly selected exam-mode path, not the default tutor mode.


**Critical interaction gate:** Some built-in quiz panels reveal correctness/rationale on the first answer tap, or support only Next/Submit without a separate confidence choice. Do not use those panels for blind-confidence study. Native interactivity is eligible only if the actual available control supports answer selection without grading, then Sure / Unsure / Guess together with the selected IDs, and exactly-once delivery. If that is not known or available, use the two text panels from the outset, not a guessed widget or an auto-graded substitute. A premature reveal voids that item's independent evidence; retain its exposure, do not infer confidence, and preserve the next unexposed item. If the exposed item cannot be validly scored, mark it withdrawn; replace later only with a genuinely independent case. New learner/no attempts means Calibrating or unknown, not Beginner, not 0%, and not zero historical progress unless independently verified.

Current default: the green ring represents the computed Readiness evidence index (Calibrating if unavailable), with observed Practice accuracy shown separately. An explicitly selected accuracy ring remains labeled Practice accuracy. Never silently interchange the metrics. Follow [START-HERE.md](../START-HERE.md) for the current launch and recovery contract.


![Fictional selection disabled/enabled states](card-style-reference.svg)

![Fictional current multi-course rings](compact-card-snapshot.svg)

[Earlier reconstruction](card-snapshot.svg) · [Post-block review](rapid-feedback-snapshot.svg)

The new-learner example keeps the neutral Calibrating ring and exact question unchanged before and after selection. The answer row alone becomes selected; confidence becomes available. This is visual acceptance, not proof of host interaction.

The snapshot is a design reference with fictional course names and data, not a device screenshot or a claim of new-client testing.

- Two independent, naturally sized cards: readiness first, question second. Support 1–5 active classes without changing the approved design.
- Readiness: one centered ring for one class; two equal-width columns for two classes; two plus one centered for three; two by two for four; two by two plus one centered for five. On narrow displays wrap to one column without changing ring styling. Long course names wrap. Green (#22c55e) circular ring on neutral track, 100-unit reference box, radius 41, stroke 8, rounded cap; centered bold ~23-unit percentage. Bold course name and smaller correct/scored caption below. Divider and separately labeled session target/count and score. Do not swap rings for bars mid-session. Show Calibrating when no scored data. Only show mastery/coverage with verified evidence.
- Question: course/deck, difficulty and original/adapted format, exact source location and stable ID above prominent ~17 px stem. Four full-width rounded MCQ rows with bold A–D, ~15 px wrapped choice, neutral circle right, at least 46 px target height. Multiple-response only where course permits.
- Selection: neutral rows until choice; selected state uses subtle translucent green fill, 2 px green outline and checked circle. Selection alone gives no feedback. Honor dark/light theme and contrast; no clipped text or nested scrolling.
- Divider, instruction, three equally sized Sure / Unsure / Guess controls. Disable until valid selection. On confidence, lock and submit the selected IDs and confidence once. Keep key and rationale off the learner-facing card. If client cannot submit, typed answer plus confidence is equivalent.
- After commitment: correct/incorrect, decisive clue, closest distractor, source, missing/extra for SATA; preserve original first answer; then display next question with same layout. Verify receipt independently of visual completion. No grade or tracker save claims before evidence.

Acceptance: show two independent cards, rings not bars; exactly four single-answer options; correct source, difficulty and format; confidence disabled before choice, no precommit answer reveal; no duplicate grading; exact-set SATA; session score separate from cumulative and mastery; typed fallback when controls fail.

This repository supplies a visual specification and a conversational prompt, not platform-specific interactive widget implementation. The offline code supplies a trusted-process reference, not a complete client/server product.

## First-response acceptance (one-link launch)

A Free-account R4 native test with explicit custom-card instructions showed working green answer selection, confidence activation and local advancement, then a correct two-question result. A short link-only test chose text fallback; re-rendering preserved its pending question but produced radio choices, a linear bar and a separate submit button. These are different acceptance outcomes. Keep a Calibrating ring empty, show observed accuracy separately after a block, and preserve the green circular index ring across responses. Confidence should directly commit once in the approved native rapid flow. A separate-submit fallback can preserve blind confidence but is not an exact design pass. See [native chat acceptance](../examples/native-chat-acceptance.md).

Once source evidence permits a practice item, display both panels in the same response, immediately. The readiness card is required even for a new learner: show Calibrating when the current criterion index is unavailable, and show verified practice accuracy separately. Present the exact pending or first eligible question, not an instruction to build a card. Use available native selectable controls with the current v1.9.2 confidence/receipt behavior. Never substitute a static snapshot or source code for live controls. In a text-only client, keep both visible sections and accept typed answer plus confidence. The [card-first startup rule](../START-HERE.md#required-first-study-response--render-both-cards) is authoritative for launch and missing-card recovery. No new UI implementation or external-client certification is implied.

## Cross-client fallback

The text-only version has the same two sections: readiness (one labeled verified score per active course, or Calibrating), then one question and the instruction to type a choice plus Sure / Unsure / Guess. Do not promise an interactive widget on another AI. Preserve all course ledgers when active course count changes, and keep session target/allocation separate from cumulative accuracy.

## Layout approval

The maintainer approved the interactive two-card demonstration on 2026-12-09. This version preserves its structure: circular readiness rings, distinct session score, four full-width options, green selection, three confidence controls, and feedback only after commitment. Update the content and metrics without changing the layout. The demonstration used fictional scores and local feedback; the recipient's actual ChatGPT client and any durable record writes remain unverified. A live study question must submit the committed selection and confidence into the chat for grading, rather than relying on a local demonstration.

## Readiness calibration

Observed practice accuracy is the first response to each distinct, valid scored item (including a genuinely different retest item once). Show it separately from the default criterion-readiness ring; a learner may explicitly request a clearly labeled accuracy ring. Neither is a guessed exam score. In detailed reports, separate original first-exposure accuracy from changed-case retest accuracy. Under each ring, when verified, show tested/mapped skills and confirmed mastered/mapped skills, label incomplete or unknown scope, and flag untested skills, correct guesses, correct-but-unsure answers, confidently wrong answers and missing confidence. Correct guesses count for accuracy but not mastery. Never count exact repeats, duplicate receipts or withdrawn items. Confirmed mastery requires distinct cases and an explicitly delayed correct/Sure retest; later contradictory evidence can revoke mastery. Do not promise readiness or a passing grade from one number.

## Rapid-block variation (v1.6.0)

Keep the approved two-card design. The question card gains a small question-number indicator and a local index into the preverified block. On each valid confidence tap, freeze that answer, reset selection and advance without a chat request. Only the final confidence tap sends the complete ordered receipt. Do not preload keys or explanations. Readiness rings remain verified pre-block figures until the server validates and records the responses. If the block fails to send, show the receipt for recovery; do not automatically resend or replay saved attempts. The student may opt to return to the original one-at-a-time drill. See [rapid mode](RAPID-BLOCKS.md).

## Plain-language cards (v1.6.1)

Keep technical fields for tracking and validation, but use meaningful learner-facing labels. This rule governs presentation only; it does not change question IDs, formats, source verification, keys, difficulty ratings, or scoring.

- Use the course's familiar name. Show "Choose one answer" for standard multiple choice and "Select all that apply" for multiple response, rather than MCQ, SATA, or internal format codes.
- Display "Difficulty: Basic" (recall/recognition), "Difficulty: Moderate" (apply knowledge to a situation), or "Difficulty: Hard" (integrate multiple cues or discriminate close alternatives). Keep the existing Foundation/Applied/Challenging classifications internally.
- Use "Instructor's question" only for an actual verified original; otherwise use "Practice question" for an authored or adapted item. Retain exact source and slide/page/timestamp. Do not reveal the answer through a topic label.
- Keep stable IDs in the receipt/manifest or copyable diagnostics rather than cluttering the question header. Preserve confidence controls and one-at-a-time display within rapid blocks.
- Label the default green rings "Readiness evidence index" (Calibrating when unavailable), and show verified Practice accuracy with its own correct/scored count. An explicitly selected practice-accuracy ring must be labeled accordingly. Neither metric is a predicted exam score. Label breadth "Skills practiced" and delayed confirmed mastery "Skills mastered" only with verified denominators; otherwise state "Coverage not verified" or "Mastery not verified" once, unobtrusively. Do not manufacture a composite readiness percentage.
- The block progress count is answered, not graded or saved. Update accuracy and evidence only after real receipt reconciliation and readback; preserve any active block when changing presentation. A label-only upgrade does not itself change a score.

## Approved rapid card and post-quiz feedback

Use [the fictional workflow snapshot](rapid-workflow-snapshot.svg). The progress counter is answered/selected block size, and the final confidence tap submits the full receipt. Keep the same card hierarchy, plain-language labels and score rings. The approved feedback reports overall, course and confidence counts and concise source-linked correction cards. One-question drill mode remains available. Do not claim a reconstructed SVG is a screenshot of a particular device.

## Readiness beyond accuracy

Use the current compact Readiness evidence index ring with separate historical Practice accuracy. If the learner explicitly requests a historical accuracy ring, preserve it with its verified correct/scored count and separate Readiness evidence status. Never relabel a small qualified subset as historical accuracy. No additional decorative labels.

## Compact cards — latest presentation contract

Keep two separate cards and circular green rings. On the readiness card, use the computed **Readiness evidence index** when available (label provisional if scope or history is incomplete), with small course labels and verified skills practiced/mapped and retained/mapped. Show raw accuracy as a distinct small count/percentage, not the readiness ring's meaning. If there is no qualified evidence, show Calibrating, not a fabricated zero. Show only the essential block progress and one short incomplete-evidence note. Put detailed exclusions, confidence calibration and history audit in the post-block review, not on every question. Do not silently substitute accuracy for readiness.

Question header: familiar class name, question number, exact source deck/page/slide/timestamp, Difficulty: Basic/Moderate/Hard, and Class original or AI-generated. For AI-generated items also show a brief neutral “Based on” line naming the actual selection basis (e.g., current final-review emphasis, verified unit weight, earlier missed skill, or spaced independent check). Do not repeat professor names, display internal IDs, use unexplained abbreviations, disclose the key, or include a hint that reveals the correct answer. Specific content clues that would give away the answer belong in feedback after commitment. If no actual hint or emphasis was verified, say source-based practice; never invent one.

After a valid answer selection, all three confidence controls must use a clearly active green filled background, high-contrast text and full-size touch targets. Before a valid selection they are genuinely disabled with muted appearance. For native chat, use a supported primary button or pressable green surface with disabled state, not a grey secondary outline. Do not confuse confidence color with correctness. On confidence commit, freeze exact choices, advance locally, and reset controls for the next question. Last confidence sends the complete receipt once. Preserve choice order, no-answer-leak, exact-set multiple-response scoring and copyable partial/full recovery. Use plain text when host controls are unavailable. This presentation contract supersedes older visual wording while retaining scoring and first-attempt safeguards.

## Confidence-control reliability hotfix (v1.9.1)

This is the current presentation rule. A learner reported confidence taps stopped working in a separate chat after the compact card change. The exact host failure is not yet established. Restore the proven interaction path before optimizing visuals. Never block studying to diagnose UI.

- Keep a single current-question selection array and an ordered committed response array. Use a synchronous per-index guard for double taps. Selection alone never sends or grades anything. Render the three confidence controls with a supported pressable or button action, not decorative SVG, an inert green box, an unsupported color token, an overlay, nested clickable controls, or a disabled ancestor.
- Use the normal working button interaction first; primary/green styling is optional if the host cannot reliably support it. A supported full-width pressable with explicit green background, dark high-contrast label, and disabled only when selection is empty is an alternative. Never trade functionality for color. Do not use a stale captured index or asynchronous state update to build the final receipt.
- On confidence tap, check current index and valid selection, synchronously latch that index, construct the complete next response array including the current answer, update local responses and clear the selection. For the last answer only, submit that exact next array once through the host's supported new-turn action. Do not wait for a rerender or effect to submit. Do not embed keys or correctness.
- Always offer a small “Copy responses / resume” control independent of confidence state. Include block ID, committed ordered IDs/answers/confidences, and current item ID plus current selection if any. A recovery receipt is explicitly partial; the current uncommitted selection is not a graded attempt. Keep the previous committed prefix. No fabricated local storage or successful delivery claim.
- If a tap does nothing, stop repeated attempts, use the copy control if available and continue the SAME block by typed letter(s) + confidence. Reconcile already-received/saved responses before any replay. If no recoverable receipt exists, acknowledge which local answers cannot be recovered; do not invent them, score them as wrong, or restart the whole session silently. A newly rendered card uses the remaining pinned item IDs in the original order. A previously rendered card in another chat does not update when GitHub changes.
- A learner can say: “My confidence buttons stopped working. Resume this exact block, preserve my completed answers, load the latest Nursing Study Coach instructions, and use working confidence controls or typed answers.” The AI should recover first and prepare a sanitized bug draft automatically, with public issue posting only when authorized.
- Verify in an actual client: select A, tap Unsure, advance once; try select-all and double tap; final response must arrive once with all answers. Verify copy recovery and typed continuation without creating extra attempts. Offline tests are not evidence that an external AI client or a previously rendered card works. If client acceptance is unavailable, label the fix as a reference/instruction update, not a confirmed live platform repair.

## Validated confidence interaction (v1.9.2)

Use the single-state interaction reference in rapid_block.BlockSession and the native-chat pattern below. Keep selection and committed responses together; use the current state synchronously and reject stale item IDs. Selection alone enables confidence, not grading. Each valid confidence commit advances exactly one item and clears selection. Construct the full final receipt before updating state; request host delivery once. A delivery-request latch is not proof that the chat received it.

The independent copy/resume action must preserve the committed prefix AND any currently selected, uncommitted choices, even before the first commit or after final delivery was requested. A recovery record is bound to the original manifest digest and block ID. Restore only after checking authoritative saved responses; require their exact prefix, and refuse conflicting/longer saves until reconciled. Keep the same IDs, options and order. The current selection remains unscored until confidence is committed. If final delivery is uncertain, reconcile the complete receipt before any replay. Never resend automatically on restore. Keep actual recovery records private. No host-independent persistence of unsent local state is guaranteed.

Live evidence reported by the maintainer from a separate study chat: the replacement green tappable controls advanced through two questions, retained the selection on the third, and did not expose answers early. It used one state for selection/committed responses, a synchronous per-item duplicate guard, final-array construction before state update, and partial recovery. This verifies those observed interactions in that chat, not final delivery, recovery after reload, or every client. Original failure cause remains unconfirmed. Offline tests separately exercise the complete final receipt and recovery edge cases. Retain green styling where the actual control works; use a supported neutral control or typed continuation otherwise.

See [confidence recovery](CONFIDENCE-RECOVERY.md).


The authoritative [card-first startup rule](../START-HERE.md#required-first-study-response--render-both-cards) governs missing-card recovery and unsupported clients. This is a visual and interaction contract, not an installed widget or guarantee that a host can render one.


## Exam sprint override

Respect the learner's requested rapid mode, course alternation and strict novelty per [EXAM-SPRINT.md](EXAM-SPRINT.md); no repeat after correct/Sure when requested. Audit source wording and distractors before release. Preserve the native blind-confidence and receipt workflow, and do not import bank-author progress.


Optional quality annotations when requested: [four-button row and receipt contract](QUESTION-QUALITY-FLAGS.md). Flags never change answers, confidence or advancement.
