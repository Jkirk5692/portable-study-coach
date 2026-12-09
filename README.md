# Portable Study Coach

**Current version: 1.1.1 — maintainer-approved layout.**

A reusable, source-first study workflow for any course. It combines instructor-aligned questions, blind confidence, first-attempt scoring, spaced retests and a consistent two-card study interface. No school-specific records or answer banks are included.

![Two-card dark-mode reference](docs/card-snapshot.svg)

## Start studying in ChatGPT (no coding)

1. Open a new chat or a private project. Upload your own authorized syllabus/blueprint, lecture slides, review guides, transcripts and released practice questions. Do not upload confidential patient information or restricted exam content.
2. Open [START-HERE.md](START-HERE.md), copy the entire starter prompt into that chat, and tell it your course(s) and desired session length.
3. Check that the coach reports what it actually accessed, and that the initial question uses a verified course source. Tap an option then Sure, Unsure or Guess. If interactive controls are unavailable, type the answer and confidence together (e.g. B Sure).
4. Continue one question at a time. Keep your private attempt ledger in your own project or authorized storage. When returning, provide the last checkpoint or exact pending question if the coach cannot access it.

This repository is instructions and reference code, not a ChatGPT integration or a hosted study service. Interactive chat controls depend on the client and model; typed answers work without a custom card. No subscription, external data provider or separate coding session is required by the instructions. The repo does not automatically read your files, gradebook or other chats.

## Optional offline reference tools

Python 3.11+, standard library only. Clone or download this standalone repository, then in its directory:

    python -m unittest -v
    python readiness.py examples/blueprint.json examples/evidence.json

- [AGENTS.md](AGENTS.md): portable AI workspace instructions.
- [CONTRACT.md](CONTRACT.md): trusted state and receipt specification.
- [docs/card-layout.md](docs/card-layout.md): approved layout, behaviors and fallback.
- `portable.py`: in-process card/receipt verification.
- `readiness.py`: weighted blueprint coverage, first-attempt accuracy, delayed mastery and next-practice order.
- `examples/`: entirely fictional data.
- [CHANGELOG.md](CHANGELOG.md): release history; [MAINTAINING.md](MAINTAINING.md): update and privacy checklist.

The Python reference is not a hosted UI, authentication service or durable database. A real app needs its own trusted store, identity, time and one-time attempt boundaries.

## Updating

Return to this repository for the latest START-HERE.md and CHANGELOG.md. Apply updated instructions to your existing private chat without resetting its question ledger. The shared repository never stores individual learners' records.

## Privacy and distribution

Keep personal notes, questions, grades, answer keys, source URLs, receipts, credentials and transcripts out of the shared repo. Use opaque source IDs. Never grant access to a private source repository just to share an isolated branch; share a separate clean repo or source-only archive. Do not fork or merge a private study history into this distribution.

Practice accuracy is not a predicted exam grade. Coverage and confirmed mastery are distinct metrics. Review the actual course material and verify uncertainty rather than silently inventing sources, question order, weights or mastery.
