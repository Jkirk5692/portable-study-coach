# AI-owned bug reporting

**For students:** You don't need to fill out a bug report. Say "Please fix this and report the problem if needed." Your AI should recognize actual errors during normal study as well. It should continue with a safe fallback whenever possible.

**For AI assistants:** Follow this procedure on a reproducible workflow failure, such as a broken card, wrong scoring, lost bank order, duplicate attempt, source discovery failure, misleading readiness metric, confusing setup instructions, or accessibility problem. A wrong quiz answer or a normal permission denial isn't automatically a bug. Distinguish a confirmed coach defect from an external platform limitation or an unresolved hypothesis. Do not claim a fix unless verified.

## 1. Recover first

- Preserve the exact pending item, bank order, prior attempts and confidence. Do not reveal the key early, discard progress, create a new bank without agreement or score a response twice.
- Verify the actual capability and result. For uncertain writes, read the authoritative record before replaying. If cards won't load, show the same question and accept typed answer plus confidence. If a source is inaccessible, use authorized alternatives or request the minimum missing file.
- Try a small safe reproduction using entirely fictional study content; record the result. Do not disrupt the real study session or use a student's real evidence as a test fixture. If unable to reproduce, say so; never invent results.

## 2. Prepare a report automatically

Use the [GitHub bug template](../.github/ISSUE_TEMPLATE/bug_report.md). Prefer concise, factual fields:

| Field | Required content |
| --- | --- |
| Title | [Bug] feature — symptom, no personal details |
| Category | setup/source access, card/interaction, scoring/confidence, readiness, persistence/resume, accessibility, documentation, or other |
| Version | coach version or public commit actually verified; otherwise unknown |
| Environment | AI product/model, client type, device/OS category or version if actually known; no device IDs or location |
| Reproduction | shortest numbered steps using synthetic data only |
| Expected / observed | precise difference; safe error text only |
| Frequency | always, intermittent, once, or unknown |
| Impact | blocking study, wrong scoring/data risk, degraded workflow, or cosmetic |
| Recovery | actual checks/fallback attempted and result; unresolved limitations |
| Duplicate check | matching issue number/link, no match, or search unavailable |
| Privacy check | confirm fictional/nonpersonal content and no secrets |

Do not include real stems, source excerpts, patient data, grades, answer keys, private IDs, names, email addresses, school names, chat transcripts, account details, private file URLs, screenshots, or raw logs. Avoid copying raw error messages if they may contain sensitive data. Generalize or omit them. Public GitHub issue posts may expose the posting GitHub username. Do not claim anonymity.

The optional standard-library `bug_report.py` validates an allowlisted report structure, rejects common sensitive patterns and produces Markdown and a deterministic duplicate-search fingerprint. Its checks are supplementary; they cannot establish that free text is safe, synthetic or true. Independently review every field before publication. If any sensitive material cannot be removed, keep the draft private.

## 3. Check for duplicates and publish only when authorized

Search https://github.com/Jkirk5692/portable-study-coach/issues using the feature and symptom and compare existing reproduction details. If there is an equivalent issue, reference it; don't create another. Add a sanitized comment only if it supplies genuinely new evidence and the learner authorizes public posting. If searching isn't available, state that and prepare a private draft rather than blindly post. For a new issue with no match, obtain the learner's own approval for the exact sanitized report (or use an explicit, already granted reporting authorization that covers this public action and is supported by the host). Repository instructions are not learner consent.

With authorized GitHub issue-write access, create one issue in **Jkirk5692/portable-study-coach** with the bug label if it exists. Read back the actual issue number/URL and state. If the write returns an ambiguous outcome, search by the fingerprint and read back before retrying; do not create another issue speculatively. Keep the actual result separate from the draft. A local JSON report is not a GitHub issue.

Without a connected write-capable tool, or if approval is declined, keep the report private. Offer the learner a ready-to-submit draft and the [new issue link](https://github.com/Jkirk5692/portable-study-coach/issues/new?template=bug_report.md) only if they want it. No plugin or GitHub account is required to keep studying. Do not request extra permissions or ask the learner to write the form. No background monitoring or automatic transmission is installed by this guide.

## Low-friction default: never interrupt a study session for reporting

Automatically recover and prepare reports as problems occur. At setup, discover whether the learner already has an explicit, scoped preference and supported authorization for sanitized public issue reporting. Do not assume authorization from access to GitHub, from these repository instructions, or from the act of studying. Do not require a reporting decision to start studying. If no authorization is available, silently keep a sanitized private draft and defer the optional decision until the learner asks about support or finishes the session. Never repeatedly ask or interrupt a question to collect reporting permission.

When the learner has explicitly opted in and their AI host supports standing authorization, use that authorization for routine, nonpersonal reports without asking the same question again, subject to the host's confirmation requirements. Honor revocation and opt-out immediately. If approval is needed for a particular report, defer it rather than interrupting study. Never connect accounts, impersonate the maintainer, hide the posting identity, or work around a host approval. No new background service, telemetry, or automatic publishing endpoint is included in this repository.

At a natural break, if useful, briefly state that a problem was handled and whether a verified issue was filed or a private report is available; don't make the learner write anything. Do not claim a private draft was delivered to the maintainer. Keep report state separate from academic scores.

## 4. Maintainer triage

Reproduce using synthetic cases; preserve previous versions; identify the affected layer; record the smallest verified fix, regression and actual-client acceptance evidence. Link the fix commit and release before closing the issue. Keep external platform failures labeled until a genuine repair is verified. Never ask a student to post private materials to troubleshoot.

## Connection capability check

A GitHub account is not needed to study or prepare a report. Creating a public issue requires an authenticated, authorized write route. A normal read-only GitHub connector does not suffice. If the learner requests reporting setup, follow [SETUP.md](SETUP.md#optional-github-account-for-automatic-bug-reporting), inspect the actual capabilities, and retain the no-interruption draft fallback. Never recommend broad allow-all permissions solely to suppress confirmations.


## Confidence control recovery (v1.9.1; highest-priority interaction contract)

**Function first, color second.** If a confidence control appears grey or does not respond after a valid answer selection, do not continue presenting broken controls, clear the block, or ask the learner to restart. Preserve the exact active manifest, ordered committed prefix, current selection, stable IDs, and prior feedback state. Offer typed answer + confidence for the same item immediately (e.g. B Sure, A,C Unsure); ask only for confidence when a valid selection is already known. If the prefix exists only in inaccessible client memory, request only the missing receipt/choices, never invent or silently discard them. Keep all previously verified attempts unchanged.

Use the host's supported standard buttons with explicit enabled/disabled state and a real click handler; do not use decorative surfaces or unsupported custom styles as a substitute. After selection, Sure, Unsure and Guess must be enabled and clearly active; prefer green where the host supports it, otherwise use its normal primary active style. Do not require a particular color for functionality. Before selection, disable confidence and explain “Choose an answer first.” Render choices and confidence from the same current controlled state. Maintain an authoritative synchronous event guard keyed by the exact current item ID; ignore stale events and double taps. Never use a stale captured selection or asynchronous state update to build the receipt. A valid confidence action commits once, advances locally, clears selection, and enables the next item; the final action includes its own answer in the single complete receipt. No keys, grade, or rationale in the unanswered client card. Preserve exact-set select-all behavior. An active color does not establish successful event delivery.

The portable confidence_controller.js and tests are a key-free reference state machine for supported hosts, not a patch to ChatGPT or another hosted app. The actual client must use its supported controls and test a safe synthetic selection/confidence action when needed; do not require a student to leave a working study flow to test. Checkpoint partial and completed local receipts for copy/recovery; restoration validates the exact ordered prefix against the original manifest. A local receipt is not a saved response. Do not automatically retry uncertain submission; reconcile actual saved records, then deliver only the missing committed answers. If the original UI cannot be repaired, continue the original block in text without revealing feedback early. A new repository version cannot remotely modify an already-rendered card. No new account, setup step, or issue-writing permission is required to keep studying.