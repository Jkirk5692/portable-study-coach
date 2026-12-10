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


## One-link and cross-account card acceptance (required before release promotion)

Use a separate new guest or independent learner account, without maintainer plugins or personal study history. Use this fictional source: “Test Lab p. 1: A triangle has three sides. A square has four equal sides and four right angles. A pentagon has five sides. P. 2: A hexagon has six sides. A rectangle has four right angles and opposite sides of equal length.” Paste only the candidate repository/ref link plus that authorized source and a request to start a two-question block; verify actual source loading, no setup essay, both panels in the first practice response, Calibrating with no history, four options, and three genuine confidence controls. Select one answer; check confidence activation, commit once, next item, copy/recovery, and one final ordered receipt. Run a separate exact-set multiple-response fixture and a single-question fixture; preserve prior IDs, order and confidence. Test on iOS/web where actually accessible. A logged-out access/login/browser-verification block is BLOCKED, not a card pass or failure; never bypass it. A supported text fallback is useful, not a native card acceptance. An independent real client must pass before marking the interaction live verified. If links are unreadable, offer the single START-HERE file and same-item typed fallback. No private data in a public report. Offline controller regressions and local design snapshots cannot certify external-client capabilities.

## Emphasis validation acceptance

A synthetic example with strongly bolded non-tested detail and a tested regular-weight line under a bold topic must preserve both in scope. Official section weights override formatting density; a later review containing an exact past question must not enter a historical predictive backtest. Test unresolved mappings, multiple mentions, shared slides and point-weighted vs question-count denominators separately. Do not score authoring, formatting, or reading as learner performance.


## Minimal repo-name launch and context discovery

- Fresh study chat: enter only the exact owner/repo name, not a long prompt. Resolve the exact public repository/default release; no coding or installation. With already accessible authorized course sources and settings, start both actual panels in the first practice response. Test the [fictional first-run source](../examples/first-run.md). Do not infer access to the fixture or any learner file if the host cannot read it.
- Given existing course, deadline, format, preferred 25-item block, and private checkpoint from authorized context, do not ask for any of those again. Recover the pending item/committed prefix first. Optional unanswered fields can wait; genuine blockers are asked only after actual discovery. If exactly one missing source blocks work, ask for that specific source; no ten-item survey or invented item. If an unresolved preference matters later, ask it at a natural break.
- Available authorized connectors may be used for scoped evidence discovery, including source files, released practice and prior progress. Unavailable or inaccessible tools stay labeled unknown. Never search unrelated accounts, expand access, request passwords, post to GitHub or transfer private files just to fill fields.
- Check public launch separately from source retrieval, readiness calculation, actual controls, final receipt delivery and resume. Native-unsupported hosts must still display both text sections with blind confidence. No synthetic offline test implies a live native pass. Default ring is readiness evidence, raw accuracy separately labeled; preserve explicit learner accuracy-ring preference. Use the pinned candidate for acceptance; do not promote stable until the required live gates are met.

- Stale/cached repo summaries and conflicting manifest markers must not be accepted as verified versions. Open CURRENT.json and the starter from the same ref, state its actual marker once, and proceed with available authorized material if manifest access fails. Test both a bare owner/repo name and explicit pinned candidate. Do not silently switch to a different release.


## Observed logged-out compatibility failure — Dec 9, 2026

Independent Chrome Guest on Windows: actual fictional two-question test supplied a pinned public commit and source facts. The host said its viewer could not access the exact commit. It returned plain-text readiness with an unsupported Beginner label, a native generic four-choice quiz, and no Sure/Unsure/Guess controls. Selecting A revealed correctness/rationale immediately; Next advanced to item 2. The second item used overlapping rectangle/square definitions. This is an observed functional quiz panel, **not** a passing coach card, successful repo load, confidence receipt, or readiness verification. No actual learner data or account identity was used. Direct raw-file retry was staged but not submitted because the attended desktop foreground guard rejected paste twice. Raw reader behavior and typed recovery remain unverified. Never claim otherwise.

Regression acceptance: attempt same-ref raw manifest and guide if repository viewer fails, then QUICK-START fallback if inaccessible. Reject a widget that reveals answers on selection or cannot collect blind confidence; test that a plain-text choice alone asks for confidence, and both readiness/question sections appear. No unsupported Beginner label, invented scores or inferred confidence. An exposed/ambiguous item is withdrawn unscored, with exposure retained. Verify one defensible option for every single-answer stem (including subset distractors). Re-run on independent clients before promotion. No requirement that a guest host have unavailable interactive controls.


## Visual acceptance and no-link bootstrap (R4)

Compare both genuine native panels with the fictional card-style-reference.svg and compact-card-snapshot.svg; review the post-block feedback reference after verified delivery. Check ring metric/Calibrating, separate accuracy, exact source/format/difficulty, full-width rows and 46px touch target, selected green/check state, disabled-before and enabled-after confidence, no changes to score or reveal on choice alone, and independent recovery. On narrow clients prefer readable wrapping, not tiny controls. Test the short README fallback and full QUICK-START.md when external retrieval is unavailable; never call these successful repo loads. Preserve the R3 premature-reveal and one-defensible-answer gates. An image or generic quiz is not a native pass. Require actual independent-client acceptance before stable promotion.


## R5 minimal launch and Free-account regression

Use [the native-chat acceptance record and exact successful fictional bootstrap](../examples/native-chat-acceptance.md). The R4 detailed-bootstrap result is evidence that the custom interaction can work on a signed-in Free account, not proof that every Free client or the shorter launch works. Compare three fresh chats with the same source: (1) bare owner/repo, (2) raw same-ref quick starter, (3) explicit short native-card launch. Record repo retrieval separately from actual native appearance and input. Test actual ring metric/Calibrating, four full-width rows, blind confidence, confidence-to-commit with no extra submit, exact pending item/option order, final ordered receipt, copy/resume recovery, and post-block layout; do not infer a pass from a label. If a host offers only radio/select/submit or text fallback, record it separately, preserve blind confidence, and do not call it the approved design. Repeat on independently available clients before promotion.


## R6 tutor feedback and visual remediation acceptance

Run the fictional acceptance in [TUTOR-FEEDBACK.md](TUTOR-FEEDBACK.md). Verify immediate received first-item grading after confidence, correct/incorrect, correct choice and exact review rationale; one committed item before Next, no answer key in the unanswered card. Verify the next question remains unchanged; duplicate taps and uncertain delivery do not create new scores. Test a wrong and a correct-but-unsure item, exact-set multi-response, interrupted prefix recovery, post-block deeper source-grounded remediation and meaningful visuals or honest text fallback. Compare the same ring layout before/after feedback. Independently exercise optional existing rapid exam mode: no in-block answer feedback; exact final ordered receipt including the last answer. Do not claim live acceptance from instructions or offline tests.


## Exam sprint override

Respect the learner's requested rapid mode, course alternation and strict novelty per [EXAM-SPRINT.md](EXAM-SPRINT.md); no repeat after correct/Sure when requested. Audit source wording and distractors before release. Preserve the native blind-confidence and receipt workflow, and do not import bank-author progress.


## Optional quality flags regression

Use a fictional two-item block. Toggle concerns on/off before selection, toggle Great and verify exclusivity, select an answer and change flags without triggering grading or advance. Confidence commits exact item, choice, confidence and optional flags once. Verify final receipt includes last item's flags, stale taps rejected, partial copy/resume retains committed flags, zero flags allowed, and flags do not change scores. Check row on narrow phone and desktop. No acceptance until observed.
