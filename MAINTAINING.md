# Maintaining the distribution

Treat this as a clean reusable product, never as a copy of a student's workspace. Keep distribution history independent of any private repository. Do not merge private branches or copy their Git metadata, and never give distribution users access to the private source repo.

For each release:
1. Update the generic starter prompt and visual contract; only generic code, synthetic fixtures and documentation may enter the distribution.
2. Run `python -m unittest -v` and the example CLI. For any UI change verify selection, confidence, one-time delivery and mobile fallback in the actual target client before claiming live acceptance. Test with fictional data.
3. Review the full file inventory, diff, and ancestry; inspect all added/changed text for personal names, grades, course-specific sources, real questions/keys, links to private stores, credentials and identifiers. Verify no submodules, symlinks, bundled private history or data exports. Automated scans are supplementary to human review.
4. Record the change in CHANGELOG.md; pin the reviewed commit for the release, update the standalone repo from its own independent history, and read back its content. Do not publish or invite collaborators unless authorized. A source branch inside a private repository is not safe to share.
5. Students keep their own records in their private projects or local files. Upgrades must not replace their question order, evidence or first attempts.

The reference code uses Python 3.11+ only; keep dependencies minimal. Maintain exact-set scoring, source validation, integrity checks and delayed mastery rules. If adopting a new persistent database or hosted UI, document security boundaries and migration behavior first.

Keep START-HERE.md self-contained and platform-neutral; verify its ten intake questions and 1–5-course rule against AI-WORKFLOW.md, card-layout.md and the deterministic tests. Keep historical commit links in VERSIONS.md. For language-model behavior, run actual-client acceptance scenarios and explicitly separate those results from unit tests. Preserve Git history; do not force-push or expose private source history.

Retain release refs and historical commits; verify a fixed bank's actual private readback instead of treating a target as a saved manifest. Test Drive/link fallback in the target client separately from code tests. Preserve repository identity and prior URLs where possible.
