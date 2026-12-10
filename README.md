# Nursing Study Coach


**Exam sprint preference overrides the tutor default.** See [EXAM-SPRINT.md](docs/EXAM-SPRINT.md) for alternating rapid blocks, strict correct/Sure retirement, source-faithful wording and distractor audits. Do not import another learner's results.
**Candidate onboarding marker:** `PSC-1.9.2-EXAM-SPRINT-R8-CANDIDATE`. [Build manifest](CURRENT.json) · [Full guide](START-HERE.md). The existing stable release is unchanged; this candidate requires actual client acceptance.

A portable, source-first study workflow for nursing and other courses. No installation or GitHub account is required to use the conversational method.

## Start studying

Tell your AI just:

> Study with Jkirk5692/portable-study-coach. Use native two-card rapid quizzes, 25 per course, alternate courses, green Sure/Unsure/Guess, feedback at block end; no repeats after correct/Sure.

Or use the [repository link](https://github.com/Jkirk5692/portable-study-coach). In an ordinary study chat, this means **start or resume studying**, not edit the repository. For a development request, follow the requested development task instead.

Verify the [build manifest](CURRENT.json) from the **same repository ref** as this README and guide. Read the actual bytes, not a search snippet or cached version label. State the verified build/marker once before practice; if unavailable or inconsistent, say “Repo version unverified” and use any available authorized study source without inventing a successful load. An unpinned name uses the current default branch; an explicitly pinned acceptance test uses its pinned ref. Never combine documents from different refs.

**AI: read [QUICK-START.md](QUICK-START.md) first**, then [START-HERE.md](START-HERE.md) for the detailed workflow as needed from the supplied ref or stable default branch. Resolve the exact repository with your actual tools. Search relevant authorized learner context, prior chats, files, class materials and existing connected apps before asking any setup questions. Fill the ten intake fields internally; ask only unresolved questions that matter. Recover an existing block before opening a new one.

Once a usable source and eligible question are available, the first practice response must contain **both** independent panels:

1. Readiness: circular green readiness evidence ring per active course, Calibrating if not measured, separately labeled verified practice accuracy and current block progress.
2. Question: source and locator, difficulty, actual format, four selectable A–D options for standard multiple choice, and real Sure / Unsure / Guess controls that commit only after selection. No answer reveal before commitment.

Use actual native interactive controls when supported. If unavailable or broken, present the same two sections in text and accept a typed choice plus confidence. Do not require a private plugin, code execution or extra account. A repo reference cannot install a widget, grant source access or guarantee client capabilities.

If the repository-page viewer cannot read this project, use the raw-file route below. If no supported reader succeeds, ask for the single QUICK-START.md file. If course sources are unavailable, request only the specific missing material or permission to use general sources. Preserve the student's original item order and responses; do not fabricate a score or save.

## Retrieval and confidence-safe fallback

If GitHub's repository-page viewer fails, try the actual public manifest and guide as plain text using your available authorized public-link reader or repository connector. For the default branch: [raw manifest](https://raw.githubusercontent.com/Jkirk5692/portable-study-coach/main/CURRENT.json), [raw guide](https://raw.githubusercontent.com/Jkirk5692/portable-study-coach/main/START-HERE.md), [raw quick start](https://raw.githubusercontent.com/Jkirk5692/portable-study-coach/main/QUICK-START.md). For a pinned branch or commit, substitute that exact ref in the raw path; never silently switch to main. A successful browser/connector read must return actual content and matching marker; a search snippet, inaccessible URL, or the learner stating a version is not verification. If both supported routes fail, use the visible instructions and available course sources or request only QUICK-START.md. Do not retry inaccessible sources indefinitely or claim the full repo was loaded. The public fallback does not authorize access to a private file.

**Critical interaction gate:** Some built-in quiz panels reveal correctness/rationale on the first answer tap, or support only Next/Submit without a separate confidence choice. Do not use those panels for blind-confidence study. Native interactivity is eligible only if the actual available control supports answer selection without grading, then Sure / Unsure / Guess together with the selected IDs, and exactly-once delivery. If that is not known or available, use the two text panels from the outset, not a guessed widget or an auto-graded substitute. A premature reveal voids that item's independent evidence; retain its exposure, do not infer confidence, and preserve the next unexposed item. If the exposed item cannot be validly scored, mark it withdrawn; replace later only with a genuinely independent case. New learner/no attempts means Calibrating or unknown, not Beginner, not 0%, and not zero historical progress unless independently verified.

## Immediate feedback and visual remediation

**Default: immediate tutor mode.** Keep the learner's preferred logical block (1–25, default 10), one question visible. A valid choice plus Sure / Unsure / Guess commits that item once to trusted grading; immediately return Correct/Incorrect, correct answer, brief decisive source-based explanation and locator, then continue. At block/time boundary review every miss and uncertain success, group key misconceptions, use source-grounded diagrams or educational images when meaningful and supported, and schedule genuinely delayed changed-case repairs. A logical block need not be one local widget. Never preload keys for local feedback. Explicit closed-book exam/rapid mode alone withholds feedback until the final ordered receipt. Preserve existing manifests/prefixes and label any requested mode change. See [tutor feedback](docs/TUTOR-FEEDBACK.md).

## Approved appearance — use these references before rendering

Native controls must preserve the design below when supported. Two separate rounded cards, circular readiness rings, full-width answers, subtle green selection, and three equally sized confidence buttons. The before/after example illustrates that a choice alone does not change readiness, reveal the key, or advance the item. The images are fictional references, not live controls; do not display them instead of the student's actual question.

![Fictional before/after selection states](docs/card-style-reference.svg)

![Fictional multi-course readiness reference](docs/compact-card-snapshot.svg)

[Post-block feedback appearance](docs/rapid-feedback-snapshot.svg)

## Short fallback when external links cannot be read

Copy this once, with an authorized source if needed:

> Use Nursing Study Coach (Jkirk5692/portable-study-coach). Find relevant authorized course files, study history and saved preferences first; fill the ten setup fields yourself and ask only real gaps. Use class sources only unless I approve others. Resume the exact pending item or begin from a verified source. Show two separate panels: Readiness with green circular rings (Calibrating if unknown; accuracy and block progress separate), then Question with source/slide, difficulty, four full-width A–D choices and real Sure / Unsure / Guess controls enabled only after selection. Keep the answer hidden until choice and confidence are committed together; commit once, give correct/incorrect, correct answer and brief source-based explanation immediately, then continue. Review actual misses with deeper source-grounded visuals at the block boundary; preserve progress and offer copy/resume. If the repo is unreadable, say version unverified and use these instructions. If the host lacks suitable interactive controls, show both text sections, accept B Sure, and never reveal the key before confidence. Do not substitute an auto-graded quiz.

[Full self-contained quick start](QUICK-START.md). This fallback does not establish repository verification or custom native support.

The [native chat acceptance record](examples/native-chat-acceptance.md) distinguishes observed success, design drift, and unverified shorter launches. A signed-in Free account demonstrated both custom cards and a full two-question result with a detailed bootstrap; raw-link-only launch retrieved the repo but selected text fallback. This short launch adds an explicit native-card request and still needs live acceptance.

## Core documentation

| Read when needed | Purpose |
| --- | --- |
| [Quick start](QUICK-START.md) | Short self-contained startup and appearance contract |
| [START-HERE](START-HERE.md) | Authoritative complete study contract, ten intake fields and fallback |
| [AI workflow](docs/AI-WORKFLOW.md) | Authorized context discovery, evidence and checkpoint rules |
| [Setup](docs/SETUP.md) | Source access and optional connections |
| [Cards](docs/card-layout.md) · [Confidence recovery](docs/CONFIDENCE-RECOVERY.md) | Native UI, blind confidence, exact-once submission and recovery |
| [Tutor feedback](docs/TUTOR-FEEDBACK.md) | Per-item feedback and deeper source-grounded remediation |
| [Rapid mode](docs/RAPID-BLOCKS.md) · [Bank continuity](docs/BANK-CONTINUITY.md) | 1–25 items per block, fixed bank and receipt |
| [Adaptive practice](docs/ADAPTIVE-PRACTICE.md) · [Nursing profiles](docs/NURSING-PROFILES.md) | Course-specific scope, novel questions and due repairs |
| [Readiness](docs/READINESS.md) · [Index](docs/READINESS-INDEX.md) · [Exam evidence](docs/EXAM-EVIDENCE.md) | Separate accuracy, coverage, mastery and evidence index |
| [Bug reporting](docs/BUG-REPORTING.md) · [Test scenarios](docs/TEST-SCENARIOS.md) | Recover first; test with fictional material; optional authorized sanitized reporting |

Keep all real class materials, keys, grades and personal study records private. This is for practice, not answering live graded assessments.

## Release and development

Follow [MAINTAINING.md](MAINTAINING.md), [CONTRACT.md](CONTRACT.md), [CHANGELOG.md](CHANGELOG.md) and [VERSIONS.md](VERSIONS.md). Stable releases remain pinned; a development candidate is not a certified client release. [Fictional first-run acceptance fixture](examples/first-run.md).

Optional standard-library Python 3.11+ reference tests (not required for students):

```sh
python -m unittest -v
python readiness.py examples/blueprint.json examples/evidence.json
```

The reference code does not discover accounts, create questions, persist learner data or install a native widget. Offline tests and visual references are not proof of live guest, mobile or signed-in card behavior.


Optional quality annotations when requested: [four-button row and receipt contract](docs/QUESTION-QUALITY-FLAGS.md). Flags never change answers, confidence or advancement.
