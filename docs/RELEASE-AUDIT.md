# Release audit — v1.9.1

## Tested implementation

Reviewed public source commit 1fda7dac309a7061af33a21b538ace3fc5cc288c. Standard-library Python 3.11 regression: 106 passing tests, plus the readiness CLI fixture. The tested private integration ran 156 tests (124 root including 106 shared and 18 retained private tests; bank-builder 7; chat-intake 12; source evidence ranker 9; backtest 4). Public/shared source parity was verified by Git blob identity, excluding the standalone .gitignore and preserving the private README. These are offline tests with synthetic fixtures, not certification of every external AI host.

| Subsystem | Covered behavior |
| --- | --- |
| Intake, course planning, configurable blocks | 1–5 courses, requested supported block length, source-first context, allocations, invalid inputs, preserved prior records |
| Key-free cards and receipt | exact option order/sets, blind confidence, digest binding, complete/partial native chat receipt, last response, duplicate and invalid ID rejection |
| Bank continuity and repair | stable IDs and manifest order, exact replay, missing history, pause/cooldown, changed case families |
| Question quality / archives | reviewed scope and key, relevance, difficulty, independence; original aliases; untimed archive without fabricated confidence or dates |
| Readiness and confidence | qualified accuracy unchanged, per-skill criterion stages, coverage weighting, independent transfer, delayed retention and demotion, provisional scope, no credit for guessing |
| Exam calibration | input digest, pre-exam snapshot, verified later outcome, explicit comparable groups, chronological candidate comparison, no automatic prediction or model deployment |
| Bug reporting | sanitized draft, duplicate checks and authorization boundaries; no mandatory GitHub setup |

## Live and boundary checks

A real ten-question native chat block previously submitted all ten responses and their confidence in one message, and the private ledger returned ten answered readbacks. The optional native receipt adapter is tested against synthetic exact manifests; an earlier unpinned historical block cannot retroactively be certified as a pinned-manifest submission. This repo is not the hosted app, an automatic source connector, a background agent or an atomic multi-item database. Actual external client rendering, submission, connector access and persistence remain host-specific. Never claim all possible execution paths were proven or that personal coefficients have been optimized without sufficient real held-out exams.

## Publication hygiene

Keep prior releases and exact source commits; no force push. Publish only generic reusable source/docs and fictional examples. No personal academic records, grades, private Drive URLs, actual questions, keys or patient data. The learner's verified evidence, frozen input, exam outcomes and personal calibration profile belong in authorized private storage. Review changes and complete an actual client acceptance check where available before claiming deployment.
