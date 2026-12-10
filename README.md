# Nursing Study Coach

**Current build: 1.9.2 · Onboarding marker: `PSC-1.9.2-LINK-01`.** [Build manifest](CURRENT.json) · [Full guide](START-HERE.md).

A free-to-access, no-code study coach designed for nursing students and adaptable to other subjects. Use any AI assistant that can read instructions. No specific AI subscription, school, coding tool, or account connection is required by this method. Your assistant's actual features and limits still apply.

## One-link setup

**Start here.** This is the current README shown on the [repository homepage](https://github.com/Jkirk5692/portable-study-coach). If you landed on the file list or got only a repository summary, open the [current README directly](https://github.com/Jkirk5692/portable-study-coach/blob/main/README.md) and verify the [build manifest on `main`](https://github.com/Jkirk5692/portable-study-coach/blob/main/CURRENT.json). Do not use old feature headings, cached summaries, or another branch to identify the build.

Send this in your own chat or private Project: **Start my study coach from https://github.com/Jkirk5692/portable-study-coach/blob/main/README.md. Verify the current build using its linked manifest, then show readiness and the first sourced four-choice question with confidence.**

Attach your authorized class files or connect your own Google Drive folder if supported. No second setup prompt, GitHub login or installation is required to read this public repo. Never put course files or results here.

### Instructions for the learner's AI

1. When asked to use this repo, start the coach rather than just summarizing it. Inspect the user's attached or authorized course material. If none is readable, ask for the one file or folder needed to begin.
2. Read [CURRENT.json](CURRENT.json) on `main` to verify the build and this README for the entry rules. [START-HERE.md](START-HERE.md) is the detailed guide, not another instruction the learner must paste. Old feature headings, snapshots and search snippets are not evidence of the current build. A different onboarding marker means do not mix the documents. Only say the build is verified if you read the current bytes. In the first reply, state the verified build once before readiness so the learner can tell that the setup loaded. If you can't open the repo, say “Repo version unverified” and keep helping from any visible source; don't claim a successful load.
3. Show readiness first. With no eligible evidence, show **Calibrating**. The ring means the readiness evidence index only when the inputs support it. Show practice accuracy separately, not a predicted grade. Do not invent a save or a durable tracker.
4. Show one source-backed question with a source locator, difficulty and four options for standard multiple choice. Keep any pending question. A selection alone never grades: wait for **Sure / Unsure / Guess**, then grade the committed first answer once. Use supported real controls or keep the same question and accept `B Sure` in plain text.
5. Keep the learner's course material, answers, scores and access links private. Use their class sources unless they approve others. The public repo supplies instructions and optional reference code, not a hosted card app or automatic access to any account.

If only the README is available, follow these rules; do not claim to have read the detailed guide. Copying the guide is only a fallback for a client that can't open the repo. The [raw build manifest](https://raw.githubusercontent.com/Jkirk5692/portable-study-coach/main/CURRENT.json) is also available.

![Two-card design reference — fictional example](docs/card-snapshot.svg)

## Current support note (v1.9.2)

If confidence buttons stop responding, ask your AI to resume the same block using the latest [START-HERE.md](START-HERE.md) and [confidence-control recovery](docs/CONFIDENCE-RECOVERY.md). Copy any completed responses first. Do not reset your progress. The update applies to newly rendered cards, not existing ones.

See the [simple setup guide](docs/SETUP.md) for attaching files and supported Drive connections.

## Faster study: rapid blocks

Study one question at a time for immediate feedback, or say **"Give me ten questions at a time."** Rapid mode lets you choose the number of questions per card (1–25 in the reference); it presents one question at a time, advances on each confidence selection, and sends one receipt at the end. The AI keeps the same source verification, question difficulty, scoring, confidence, mastery and review standards. No answer keys in the client card; feedback and verified score updates follow the submitted block. [Rapid mode and safe fallback](docs/RAPID-BLOCKS.md).

## What the coach handles

- Discover available authorized files, notes, prior chats and progress before asking setup questions. Never claim to have searched unavailable sources.
- Support one to five active classes; add, remove, pause or switch classes without losing prior attempts.
- Build course plans from actual review guides, instructor notes and assessment formats. If something is unknown, label it unknown.
- Use ten simple setup questions as an adaptive checklist, not a compulsory survey. [Read the intake questions](START-HERE.md#the-ten-setup-questions).
- Use the approved two-card layout: readiness rings by class, then one question with answers and Sure / Unsure / Guess. Text-only assistants use the same sequence in plain text.
- Preserve the first answer, review the decisive clue and schedule fresh, spaced practice for uncertain or missed skills. Keep session score, cumulative accuracy, tested coverage and confirmed mastery distinct.
- Maintain a verified ordered bank and private checkpoint when supported. Resume from real records, not guessed progress. With no persistent storage, provide a portable checkpoint in chat.

## Nursing-first and customized by your AI

Automatically build a course profile for each active class from the learner's authorized evidence: program/level where relevant, instructor style, current assessment scope, question formats, verified sources, deadlines, preferences and past evidence. The AI makes and maintains these choices; the learner never edits a config file, builds a tracker or fills out a profile. Ordinary requests such as “make it harder,” “use simple words,” or “switch classes” update only the relevant settings after a context check. For nursing, use course-appropriate assessment cues, pathophysiology, clinical judgment, prioritization, interventions, safety, medications, patient education, delegation and dosage calculations only where the verified course scope calls for them. Do not assume that a school exam uses NCLEX or ATI formats; match the instructor's actual format. Verify units, dose/formula references, rounding rules and source-specific answer keys before scoring. Clearly separate practice from real patient-care advice and active graded assessments. Other subjects use the same method without nursing-specific assumptions.

The AI checks its available context before asking the student for any customization decision. The green ring shows a supported readiness evidence index or Calibrating. Observed practice accuracy is separate from readiness, coverage, retention and confidence. [Readiness guide](docs/READINESS.md) explains exactly how evidence is calculated.

## Something isn't working? Your AI handles the report

Just say **"Something isn't working; please fix it and prepare a bug report."** The AI should also notice failures during ordinary studying without being asked. It preserves your progress, tries a safe fallback, reproduces the problem with fictional data, and checks [existing issues](https://github.com/Jkirk5692/portable-study-coach/issues). It writes the report using the [bug-report guide](docs/BUG-REPORTING.md) and [GitHub issue template](.github/ISSUE_TEMPLATE/bug_report.md).

You do not need to write a report or install GitHub to study. If your AI already has your explicit standing authorization and supported issue-writing access, it can file routine privacy-checked reports without repeated approval, subject to the host's controls. Otherwise it prepares the report privately and defers optional approval until a natural break; study continues without interruption. GitHub issues are public and may show your GitHub username; automatic preparation is not consent to publication. Otherwise the AI keeps the report private and can offer a ready-to-submit draft. It must never share course files, patient details, grades, question banks, chat history, or private links.

A free GitHub account is optional for students who want issue reporting. Google or Apple sign-in can simplify signup. The AI must check for real issue-writing access; the standard ChatGPT GitHub connection alone is read-only. [Optional account setup](docs/SETUP.md#optional-github-account-for-automatic-bug-reporting). Never make this a prerequisite for study.

## Exam-specific readiness

The AI can reconcile relevant earlier questions for the upcoming exam, not just today's session. Only sufficiently discriminating, valid, source-verified questions qualify for exam practice accuracy; easy or flawed questions remain separate from that score. See [exam evidence reconciliation](docs/EXAM-EVIDENCE.md). Historical practice accuracy is retained.

## Adaptive study and post-quiz review

[Original approved feedback reference](docs/rapid-feedback-snapshot.svg)

![Fictional rapid-study and feedback layout](docs/rapid-workflow-snapshot.svg)

Choose your questions per card. The coach reviews your old and new exam evidence, prioritizes high-emphasis gaps and confidence mistakes, and provides the approved concise post-block breakdown. [Adaptive practice](docs/ADAPTIVE-PRACTICE.md).

## Readiness beyond accuracy

The coach measures quality-filtered, exam-relevant knowledge, breadth, confidence, independent transfer and delayed retention. The [criterion readiness index](docs/READINESS-INDEX.md) is a transparent evidence rubric, not a predicted grade. Keep immutable personal pre-exam snapshots and compare later verified outcomes privately.

## Help and documentation

| File | What it does |
| --- | --- |
| [START-HERE.md](START-HERE.md) | Complete instructions to give any AI; includes ten plain-language questions |
| [AI workflow](docs/AI-WORKFLOW.md) | Detailed discovery, intake, planning, study and resume rules |
| [Card layout](docs/card-layout.md) | Approved visual layout and accessibility fallback |
| [Simple setup](docs/SETUP.md) | Drive-first, GitHub optional |
| [Bank continuity](docs/BANK-CONTINUITY.md) | Preserve real question banks and first attempts |
| [Nursing profiles](docs/NURSING-PROFILES.md) | Automatic course and instructor adaptation, with no manual settings |
| [Readiness guide](docs/READINESS.md) | Accuracy, breadth, confidence, retention and source gaps |
| [Bug reporting](docs/BUG-REPORTING.md) | AI diagnosis, recovery, duplicate checking and safe reporting |
| [Rapid practice](docs/RAPID-BLOCKS.md) | Ten-question delivery, complete receipts, safe resume and feedback |
| [Test scenarios](docs/TEST-SCENARIOS.md) | Repeatable assistant acceptance checks |
| [AGENTS.md](AGENTS.md) | Entry instructions for agents that read repo instructions |
| [CONTRACT.md](CONTRACT.md) | Optional trusted scoring and receipt contract |
| [CHANGELOG.md](CHANGELOG.md) | Updates and previous versions |
| [MAINTAINING.md](MAINTAINING.md) | Safe release and privacy checklist |

## Optional offline tools for developers

Python 3.11+; standard library only. Not needed to study with an AI. Run from the downloaded repository:

    python -m unittest -v
    python readiness.py examples/blueprint.json examples/evidence.json

`bank_manifest.py` validates a complete key-free ordered bank and selects the next item from verified terminal IDs. `study_session.py` supplies deterministic intake, one-to-five-course allocation, and readiness layout reference helpers. `portable.py` verifies in-process attempts and receipts. `readiness.py` computes weighted coverage, accuracy and delayed mastery. These are reference modules, not a hosted app or AI connector. They do not access accounts, search files, store real learner data or generate course questions on their own.

## Privacy, learning and updates

Keep learner files, course materials, grades, names, identifiers, question keys, and study records in the learner's own authorized private workspace. Do not add them to this public repository. Use the method for practice, not to obtain answers during live graded assessments. Never upload patient identifiers, restricted assessment materials, or other confidential information.

Return to this same repository to get newer instructions. Ask your AI to apply them to your existing checkpoint, preserving stable question IDs, first attempts and score history. Older source versions remain in Git history. The design is portable, but different AIs and devices may not render interactive cards or persist progress; the text workflow works without those features. No external AI client is guaranteed or certified.

## Plain-language labels (1.6.1 feature history, not the current build)

Keep technical fields for tracking and validation, but use meaningful learner-facing labels. This rule governs presentation only; it does not change question IDs, formats, source verification, keys, difficulty ratings, or scoring.

- Use the course's familiar name. Show "Choose one answer" for standard multiple choice and "Select all that apply" for multiple response, rather than MCQ, SATA, or internal format codes.
- Display "Difficulty: Basic" (recall/recognition), "Difficulty: Moderate" (apply knowledge to a situation), or "Difficulty: Hard" (integrate multiple cues or discriminate close alternatives). Keep the existing Foundation/Applied/Challenging classifications internally.
- Use "Instructor's question" only for an actual verified original; otherwise use "Practice question" for an authored or adapted item. Retain exact source and slide/page/timestamp. Do not reveal the answer through a topic label.
- Keep stable IDs in the receipt/manifest or copyable diagnostics rather than cluttering the question header. Preserve confidence controls and one-at-a-time display within rapid blocks.
- Label practice accuracy separately from the readiness evidence index. Neither predicts the exam grade. Show the verified correct/scored count. Label breadth "Skills practiced" and delayed confirmed mastery "Skills mastered" only with verified denominators; otherwise state "Coverage not verified" or "Mastery not verified" once, unobtrusively. Do not manufacture a composite readiness percentage.
- The block progress count is answered, not graded or saved. Update accuracy and evidence only after real receipt reconciliation and readback; preserve any active block when changing presentation. A label-only upgrade does not itself change a score.

## Approved adaptive rapid study (v1.8.0)

Ask only if not already known: **"How many questions would you like per card?"** This is part of the existing study-preference intake, separate from the overall session question target. One question gives immediate feedback; 2–25 questions can advance locally and send one ordered receipt at the end. Offer a default of 10 for rapid study if the learner has no preference; do not make choosing a setting a blocker. If the host cannot reliably render a requested larger block, explain and split it into supported blocks (reference maximum 25) while preserving the target and exact item order. Apply preference changes to the next block, never an unfinished block. Do not ask again when a choice is already recorded.

Use the approved one-visible-question card, green readiness-evidence rings (or Calibrating) and a separate Practice accuracy count, plain-language format, difficulty and provenance, exact source/locator, full-width options and Sure/Unsure/Guess. Freeze each committed answer without revealing feedback until the block is submitted. The final confidence selection must include its own answer and submit once. After verified delivery and private readback, display the total/per-course score, correct/attempted by confidence, and a short review of every miss: selected answer and confidence, correct answer, decisive cue, closest distractor, missing/extra selections for select-all, and class source. Reinforce correct-but-uncertain answers briefly. Keep an optional partial receipt and single-question fallback.

Before creating a block, check available source material and old evidence. Audit the current bank for ambiguous keys, giveaway or too-easy distractors, mismatched formats, duplicates and missing in-scope decisions. Preserve original IDs and first attempts; never silently edit an answered item. Label a stronger replacement with a new revision/ID and a distinct meaningful case when testing transfer. Keep basic teaching and authentic original recall separate from qualified exam evidence. Create missing questions only after verifying an exact class source and defensible key; make alternatives plausible and parallel. No padded or guessed coverage.

Rank current instructor emphasis separately from performance. Use verified unit budgets over a rolling sequence, and explicit review cues if weights are unknown. Prioritize high-weight untested decisions and due confidently wrong repairs. Wrong/Unsure or Guess calls for teaching and a later changed case; correct/Guess or Unsure gets a later independent check; repeated correct/Sure moves down in priority, and confirmed delayed mastery is maintenance rather than endless re-drilling. Do not infer mastery from one item, an easy item, an exact replay or an immediate coached response. Never invent a probability that a specific question is on the exam. Archive evidence may influence routing even if incomplete; include it in qualified accuracy only after exact identity, key, result, source relevance and quality are reviewed. Untimed archived originals do not supply delayed-mastery evidence. Unknown confidence stays unknown.

Read [adaptive practice](docs/ADAPTIVE-PRACTICE.md) and [the reconstructed visual reference](docs/rapid-workflow-snapshot.svg).
## Compact cards — latest presentation contract

Keep two separate cards and circular green rings. On the readiness card, use the computed **Readiness evidence index** when available (label provisional if scope or history is incomplete), with small course labels and verified skills practiced/mapped and retained/mapped. Show raw accuracy as a distinct small count/percentage, not the readiness ring's meaning. If there is no qualified evidence, show Calibrating, not a fabricated zero. Show only the essential block progress and one short incomplete-evidence note. Put detailed exclusions, confidence calibration and history audit in the post-block review, not on every question. Do not silently substitute accuracy for readiness.

Question header: familiar class name, question number, exact source deck/page/slide/timestamp, Difficulty: Basic/Moderate/Hard, and Class original or AI-generated. For AI-generated items also show a brief neutral “Based on” line naming the actual selection basis (e.g., current final-review emphasis, verified unit weight, earlier missed skill, or spaced independent check). Do not repeat professor names, display internal IDs, use unexplained abbreviations, disclose the key, or include a hint that reveals the correct answer. Specific content clues that would give away the answer belong in feedback after commitment. If no actual hint or emphasis was verified, say source-based practice; never invent one.

After a valid answer selection, all three confidence controls must use a clearly active green filled background, high-contrast text and full-size touch targets. Before a valid selection they are genuinely disabled with muted appearance. For native chat, use a supported primary button or pressable green surface with disabled state, not a grey secondary outline. Do not confuse confidence color with correctness. On confidence commit, freeze exact choices, advance locally, and reset controls for the next question. Last confidence sends the complete receipt once. Preserve choice order, no-answer-leak, exact-set multiple-response scoring and copyable partial/full recovery. Use plain text when host controls are unavailable. This presentation contract supersedes older visual wording while retaining scoring and first-attempt safeguards.

[Compact card reference (fictional)](docs/compact-card-snapshot.svg) · [Criterion readiness and private calibration](docs/READINESS-INDEX.md).

## Confidence-control reliability hotfix (v1.9.1)

This earlier hotfix remains in effect alongside the 1.9.2 validated interaction below. A learner reported confidence taps stopped working in a separate chat after the compact card change. The exact host failure is not yet established. Restore the proven interaction path before optimizing visuals. Never block studying to diagnose UI.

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

See [confidence recovery](docs/CONFIDENCE-RECOVERY.md) from the repository root.