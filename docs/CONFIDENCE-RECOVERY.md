# Confidence-control recovery

## Confidence-control reliability hotfix (v1.9.1)

This is the current presentation rule. A learner reported confidence taps stopped working in a separate chat after the compact card change. The exact host failure is not yet established. Restore the proven interaction path before optimizing visuals. Never block studying to diagnose UI.

- Keep a single current-question selection array and an ordered committed response array. Use a synchronous per-index guard for double taps. Selection alone never sends or grades anything. Render the three confidence controls with a supported pressable or button action, not decorative SVG, an inert green box, an unsupported color token, an overlay, nested clickable controls, or a disabled ancestor.
- Use the normal working button interaction first; primary/green styling is optional if the host cannot reliably support it. A supported full-width pressable with explicit green background, dark high-contrast label, and disabled only when selection is empty is an alternative. Never trade functionality for color. Do not use a stale captured index or asynchronous state update to build the final receipt.
- On confidence tap, check current index and valid selection, synchronously latch that index, construct the complete next response array including the current answer, update local responses and clear the selection. For the last answer only, submit that exact next array once through the host's supported new-turn action. Do not wait for a rerender or effect to submit. Do not embed keys or correctness.
- Always offer a small “Copy responses / resume” control independent of confidence state. Include block ID, committed ordered IDs/answers/confidences, and current item ID plus current selection if any. A recovery receipt is explicitly partial; the current uncommitted selection is not a graded attempt. Keep the previous committed prefix. No fabricated local storage or successful delivery claim.
- If a tap does nothing, stop repeated attempts, use the copy control if available and continue the SAME block by typed letter(s) + confidence. Reconcile already-received/saved responses before any replay. If no recoverable receipt exists, acknowledge which local answers cannot be recovered; do not invent them, score them as wrong, or restart the whole session silently. A newly rendered card uses the remaining pinned item IDs in the original order. A previously rendered card in another chat does not update when GitHub changes.
- A learner can say: “My confidence buttons stopped working. Resume this exact block, preserve my completed answers, load the latest Nursing Study Coach instructions, and use working confidence controls or typed answers.” The AI should recover first and prepare a sanitized bug draft automatically, with public issue posting only when authorized.
- Verify in an actual client: select A, tap Unsure, advance once; try select-all and double tap; final response must arrive once with all answers. Verify copy recovery and typed continuation without creating extra attempts. Offline tests are not evidence that an external AI client or a previously rendered card works. If client acceptance is unavailable, label the fix as a reference/instruction update, not a confirmed live platform repair.

## Reference interaction

Use a real supported control. Keep one local selected array, one response array and a synchronous commit guard. The last tap constructs the final receipt from the new array, not the old state. Keep a separate copy action available before and after completion. The native host determines actual rendering and delivery support; use typed continuation when unsupported. No new host UI deployment is claimed.

## Validated confidence interaction (v1.9.2)

Use the single-state interaction reference in rapid_block.BlockSession and the native-chat pattern below. Keep selection and committed responses together; use the current state synchronously and reject stale item IDs. Selection alone enables confidence, not grading. Each valid confidence commit advances exactly one item and clears selection. Construct the full final receipt before updating state; request host delivery once. A delivery-request latch is not proof that the chat received it.

The independent copy/resume action must preserve the committed prefix AND any currently selected, uncommitted choices, even before the first commit or after final delivery was requested. A recovery record is bound to the original manifest digest and block ID. Restore only after checking authoritative saved responses; require their exact prefix, and refuse conflicting/longer saves until reconciled. Keep the same IDs, options and order. The current selection remains unscored until confidence is committed. If final delivery is uncertain, reconcile the complete receipt before any replay. Never resend automatically on restore. Keep actual recovery records private. No host-independent persistence of unsent local state is guaranteed.

Live evidence reported by the maintainer from a separate study chat: the replacement green tappable controls advanced through two questions, retained the selection on the third, and did not expose answers early. It used one state for selection/committed responses, a synchronous per-item duplicate guard, final-array construction before state update, and partial recovery. This verifies those observed interactions in that chat, not final delivery, recovery after reload, or every client. Original failure cause remains unconfirmed. Offline tests separately exercise the complete final receipt and recovery edge cases. Retain green styling where the actual control works; use a supported neutral control or typed continuation otherwise.

### Reference controller API

- `BlockSession(block)`: validates the key-free ordered manifest.
- `select(item_id, option_id)`: choose one or toggle multi-response; returns current selection and enabled state.
- `confirm(item_id, confidence)`: synchronously commits current valid selection; returns receipt only at completion. Call supported host send exactly once for that returned receipt. Invalid, stale, empty or repeated commits fail closed.
- `recovery()`: copy private checkpoint with version, block ID, manifest digest, ordered responses, current item ID, selected option IDs, delivery_requested. Zero committed answers are allowed. This is not a save receipt.
- `BlockSession.restore(block, recovery, expected_digest=..., verified_prefix=...)`: validates exact original manifest and saved prefix. The caller first verifies the authoritative ledger and canonical option IDs, including legacy answer-letter conversion. A completed delivery latch remains latched on restore. `checkpoint()` retrieves the completed receipt for reconciliation; it does not send it.
- Legacy `commit`, `checkpoint`, `finish` remain supported. Do not combine final auto-emission with legacy finish. Do not confuse Python tests with live host behavior.

### Native chat interaction pattern

A native host can use this equivalent single-state pattern. The exact block, option IDs, manifest digest and recovered state must come from the actual reviewed block; never invent a digest. Below is pseudocode, not a deployed host UI.

```text
state = { responses: verified_recovered_prefix, selected: recovered_choice,
          delivery_requested: false }
current = original_items[state.responses.length]
onSelect(rendered_item_id, option_id):
    old = synchronously_read_current_state()
    reject if original_items[old.responses.length].id != rendered_item_id
    validate and toggle or replace option IDs
    update synchronous state, then request render
onConfidence(rendered_item_id, confidence):
    old = synchronously_read_current_state()
    reject stale item ID, empty/invalid selection, or invalid confidence
    nextRows = old.responses + [current item + exact selection + confidence]
    next = { responses: nextRows, selected: [],
             delivery_requested: nextRows.length == original_items.length }
    finalReceipt = validate_and_build(nextRows) if complete else null
    update synchronous state/latch before rerender
    if finalReceipt: request host send once, never on a render/effect
onCopyResume:
    copy exact current recovery state, independently of confidence controls
```

The actual supported UI must use real pressable actions, no nested clickable ancestor, no unsupported color token. Keep dark text on the active green fill, disable only when selection is invalid/empty, and preserve neutral fallback. If a client cannot expose copy/restore, keep typed checkpoints in the chat after each answer or use one-question mode; never guarantee lost local state can be reconstructed.

### Verification record

Nitro Python 3.11: eight interaction tests passed (activation, invalid confidence, advance/stale taps, select-all toggle, zero-prefix and partial recovery, conflict/tamper rejection, final receipt/latch at sizes 1/2/10/25, and independent copy). Full public regression 113/113 plus CLI example passed. Reported live test is limited to two advances and selected third answer. New live final receipt and interruption/reload recovery remain separate acceptance checks.
