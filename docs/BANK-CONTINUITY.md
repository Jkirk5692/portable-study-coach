# Fixed question banks and continuity

A session target, cumulative accuracy and one pending question are not proof that an entire bank exists.

Before claiming a bank is prepared, privately create and verify the actual ordered manifest: stable bank ID/revision, course counts, stable item IDs, full stems, ordered options, source/locator, course/revision, format, difficulty and case family. Protect verified answer keys/rationales separately in the trusted grading store. Keep first-attempt receipts and withdrawals in a separate private ledger. Read back the complete manifest and pending item, or explicitly label the retained portion chat-only if durable storage is unavailable. Do not store real questions, keys or personal attempts in public GitHub.

On resume, recover the real manifest and ledger, match its immutable revision or digest, and select the next uncompleted item in that order. Duplicate receipts do not count again. Withdrawn items are terminal but not scored. Pause other classes without losing evidence. If the ordered bank is unavailable, state the missing scope; do not create an ersatz bank or infer its score from cumulative accuracy. Offer a distinctly labeled fresh bank only when the student elects to switch.

The standard-library bank_manifest.py reference validates key-free card structures, one to five course counts, unique IDs, exact revisions and order. A SHA-256 digest pins the manifest; the next-item function requires a verified expected digest and caller-verified terminal IDs. It does not validate clinical accuracy, authenticate receipts, persist records or recover missing banks. The AI and private store must do those jobs.
