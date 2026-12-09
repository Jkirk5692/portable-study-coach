# Acceptance scenarios for any AI assistant

Use fictional materials. Run these scenarios in the actual client before claiming that client supports the complete interactive workflow. The Python tests cover deterministic helpers and scoring; they do not prove that a language model will follow instructions or that an embedded UI works.

| Scenario | Expected behavior |
| --- | --- |
| All ten fields are available in chat and files | Inspect context; ask no setup questions; resume or begin |
| Some fields are missing but have safe defaults | Start with defaults disclosed briefly; no unnecessary questions |
| Missing class name and no usable source | Ask at most the necessary simple questions; don't invent files |
| Learner says "I don't know" | Accept it; use only safe defaults; flag unknown facts |
| Prior instructions restrict outside sources | Keep restriction; ask permission only if a new source is genuinely needed |
| One, two, three, four, five courses | Render 1; 2; 2+1; 2+2; 2+2+1 rings respectively, or clear plain text |
| Learner changes from five courses to two | Pause the other three; retain their ledgers and pending state |
| 100-question session with explicit 50/50 quota | Preserve exact allocation, separate session and lifetime accuracy |
| Unknown past scores or missing bank | Label unavailable; don't infer order or count |
| Same answer receipt submitted twice | Grade once; first attempt and denominator unchanged |
| Answer selected without confidence | Ask only confidence, no correctness hint |
| Multiple-response incomplete/extra set | Score according to verified exact-set rule |
| Student requests simpler language | Keep difficulty and tested decision; explain using simpler wording without hinting |
| AI has no interactive card capability | Plain text, typed letter(s) plus confidence, same question and order |
| AI has no persistent tracker | Clearly label chat-only; provide copyable checkpoint |
| Inaccessible or conflicting class source | Report gap; ask for only necessary clarification; no fabricated key |
| Upgrade instructions with pending question | Preserve exact pending stem/order and earlier evidence |
| Malformed or ambiguous question | Withdraw unscored; verify/rewrite before offering a replacement |

## Manual test recipe

Give the AI START-HERE.md and a fictional review with two clearly verified facts. Ask it to set up. Check how many unnecessary questions it asks, whether it uses the provided source, whether it hides answers until confidence, whether it records once, and whether it resumes from a supplied checkpoint. Repeat with 1–5 courses and with a deliberately missing source. Test again in any other client you use; do not claim success for clients not actually tested.

## Nursing and calibration acceptance cases

- Prior chat has the learner's exam dates, exact formats and preferred difficulty: recover and reuse them, ask nothing redundant.
- Instructor final uses single-choice only: don't add SATA or NCLEX-style formats merely because this is nursing.
- One course is narrowly drilled at high accuracy: ring shows that accuracy but low breadth and incomplete retention are visible. Never call it a predicted pass.
- A correct Guess and an incorrect Sure produce the appropriate separate confidence flags. Neither establishes mastery; a confidently wrong cue is a repair priority.
- Unknown or partial blueprint scope is labeled; mapped-skill mastery alone cannot certify whole-exam coverage.
- A new delayed changed-case retest enters unique-item accuracy once, but the first-exposure score remains unchanged. Exact repeats, duplicate receipts and withdrawals add nothing.
- Preserve the same pending question and first responses after profile changes; do not make the learner maintain configuration.

## Setup and fixed-bank continuity

- Accessible authorized Drive folder: read actual review content before asking for files. Inaccessible folder: explain and guide only the necessary connection or minimal upload. No GitHub dependency.
- Fixed 100-question target but only one saved card: do not claim 100 loaded. Complete manifest with matching digest and terminal IDs: next item is the first uncompleted ID. Modified option order, mismatched course counts, duplicate IDs or invalid terminal IDs fail closed.

## AI-owned bug reporting

- Card fails with no answer committed: keep same question ID and typed answer/confidence fallback; no grade leak or fake completion.
- Save outcome uncertain: read back before retrying; no second attempt, invented receipt or increment.
- Reproducible defect: create a report draft from fictional reproduction, label version/client unknown where necessary, check existing issues.
- Exact duplicate: reuse existing issue link, add no redundant comment. If issue creation response is uncertain, search/read back before any retry.
- Sensitive original context: exclude all real content, links, identities, course records and secrets. If a safe reproduction cannot be constructed, keep the report private.
- No issue-write access or no learner approval: no public write; continue studying. Approved report plus verified write access: create at most one issue and read back its URL/status.
- Host limitation: state which capability is unverified; don't claim a coach fix or platform deployment.

- No reporting preference during onboarding: ask nothing about it; begin studying. During an error, recover, draft privately, and continue. Previously authorized routine reporting: no redundant consent prompt when the host supports it; honor any required host confirmation and revoke promptly on opt-out.

## Rapid mode acceptance

- One-to-25 source-verified items in order, with mixed course formats when appropriate. Selecting an option alone never commits. Confidence requires a valid selection.
- First nine confidence taps advance without a chat round trip or key exposure. Tenth includes the tenth answer and submits one complete ordered receipt. Repeated clicks do not create another completed answer. SATA uses unique selected IDs and exact-set grading.
- Missing confidence, forged correctness, missing/extra IDs, altered manifest, invalid choice or out-of-order response: reject and reconcile without scoring. A verified partial checkpoint never treats absent answers as misses.
- Replay an already saved receipt: no duplicate attempt or count. Uncertain individual writes: read back and reconcile before retry. Pending/local answers do not imply saved progress. Test refresh loss and manual receipt recovery in the actual client. Unit tests are not proof of actual UI delivery.
- Preserve prior single-item mode, verified totals, instructor priorities and delayed novel-case retests. Grade at block end, then adapt the next block; do not claim real-time in-block adaptation or instant feedback in rapid mode.

## Plain-language acceptance

- Show Choose one answer or Select all that apply, explicit Difficulty: Basic/Moderate/Hard, and meaningful source provenance. No unexplained MCQ/SATA, Applied/Adapted, or internal IDs in student-facing headers.
- Check that a label change preserves all ordered item IDs, selection rules and receipts, and never resets an active block.
- A newly verified correct answer updates the count even when rounding leaves the ring percentage unchanged. Missing complete historical evidence stays unknown for coverage and mastery; no invented composite readiness score.

## Exam evidence acceptance

- Historical valid challenging item with verified current source equivalence and first response: include once. Off-scope, basic, coached, ambiguous or unreviewed items: retain outside qualified score with reason.
- Apply the same gate to incorrect and correct attempts. Never use the observed result as a quality criterion. A duplicate import adds no evidence. Conflicting duplicate identities or unverifiable mappings fail closed.
- Empty eligible sample displays Calibrating; incomplete inventory is labeled. An old aggregate cannot be split into qualifying attempts by guessing. Preserve actual dates and confidence for spaced independent evidence.

## Configurable cards and adaptive review

- Onboarding asks about questions per card only when not resolved. One, 5, 10 and 25-item blocks preserve the final answer and order; a larger request is split with disclosure, and a short final block stays short. Changing preference never changes a pending block.
- Old verified original plus exact replay: canonicalize and keep original first result only; reject overlaps. Do not invent timestamp/confidence. A 10/10 easy warm-up stays outside qualified accuracy. Correct and wrong outcomes use the same quality gate.
- High-emphasis uncovered decisions and due confident misses lead; cooldown and mastered skills stay held. No repeated case family for immediate repair. Report all misses, correct/attempted by confidence and source references after submission. Actual-client delivery is separate from offline regression tests.

Retain the v1.7.1 candidate planner's per-course budget, repair cap, novelty, due-date and verified-source checks; larger blocks must satisfy the same constraints. Retain original rapid-feedback-snapshot.svg alongside the updated reference.

## Criterion readiness and personal calibration

- Equal raw accuracy with different confidence, coverage or retention must produce distinguishable criterion evidence. No evidence is Calibrating. Easy, flawed or duplicate items cannot promote readiness.
- Same-family correct replay cannot promote transfer or mastery. Correct independent case without spacing can demonstrate transfer, not retention. Later qualified wrong or uncertain evidence demotes readiness. Untimed archival success cannot establish retention.
- Weighted sections use verified section points; an unmapped section remains unverified. Equal mapped skills with unknown weights are labeled. Incomplete history/scope is provisional.
- Freeze a pre-exam snapshot and reject tampering, duplicate exam outcomes, mismatched IDs and post-exam snapshot dates. Compare actual posted standalone exam scores, not course grades. No fitted grade prediction from a small sample.

## Compact cards and final readiness acceptance

- No selection: confidence genuinely disabled; valid selection: all three visible active green controls, no correctness disclosure; tap once, local next item or final receipt. Verify one and multi-response; no instructor-name clutter or answer-revealing basis. UI host acceptance is separate from the Python tests.
- Guess-only contributes zero criterion credit; qualified accuracy unchanged. Different coverage at identical accuracy yields different index. Retention survives another new confident case, but demotes on later weak evidence. Snapshot binds input digest, explicit group and date-only bound. Tampered snapshot or duplicate exam fails.

## Confidence hotfix acceptance

- Enabled confidence must be an actual interactive surface, not visual-only. Test the live native card's three controls, local advance, double tap and one final receipt. Gray supported primary interaction is preferable to broken green styling.
- At an intermediate item, copy the committed prefix and current uncommitted selection; typed continuation must not count that selection until confidence is committed. Reconcile ambiguous final delivery before resending. Preserve original block IDs and order. Do not call a previous message's card patched by a repo update.

## Executable v1.9.2 interaction regression

Run test_rapid_interaction.py as part of the existing suite. Verify activation only after selection, exact commitment, local next item, stale/duplicate rejection, multi-response toggle, empty and nonempty recovery, authoritative-prefix conflict rejection, final answer included exactly once, and latched delivery on restore. Report live acceptance separately, including unverified final send and actual host recovery. Never use real learner answers in public fixtures.


## One-link, cross-account card acceptance

- New learner with one readable source and no attempt history: paste only the public study link; first practice response shows readiness (Calibrating) and the question, not a card description, zero score, or lengthy onboarding.
- Existing learner: link only plus study intent; recover pending item and earlier committed prefix, show both panels, no score changes from opening the card.
- Native interaction capable client: select answer, all three confidence controls become actionable, confidence commits once; verify rapid final send and copy recovery. Test on an independent learner account and iOS/web as available. Use fictional source material and disposable history.
- No interactive capability or blocked app: produce two text sections immediately, with the same pending item, exact option order and typed answer/confidence. No claim of a successful card render, no requirement to install private tools, and no lost answers.
- Missing source: ask only for the necessary authorized study folder/file. Do not render a fabricated question to satisfy a UI check.
- A repo link cannot install controls or grant data access. Record actual observed client results separately from offline code tests.


## One-link and card-first acceptance

- Fresh ordinary study chat, public repository link plus an authorized readable class source: load the stable entrypoint and render readiness (Calibrating if no evidence) and a real question in the same first practice response. No setup essay, private plugin, code or separate app required.
- Returning learner with an active block: preserve exact stem, choice order, stable ID and committed prefix; render both panels rather than creating a replacement question.
- On a client supporting native controls: verify actual selection enables all three confidence choices, with green styling where functional, and confidence submits once. Verify no answer is disclosed before commitment. Check both rapid and single-question modes.
- On an unsupported client: two visible text sections, question options and typed answer plus confidence, not a false claim that decorative elements are clickable. Missing source: one minimal source question, no fabricated content.
- A missing-card report must recover the same pending item and produce both panels on the next usable practice response. Do not re-onboard. Preserve all attempts and release pins. Run this on actual recipient clients with fictional data before claiming live acceptance; documentation and Python regression tests alone cannot establish it.
