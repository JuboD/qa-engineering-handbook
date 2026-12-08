# State transition testing

**Audience:** QA engineers investigating stateful web, mobile, API, or gaming behavior. **Prerequisites:** a defined behavioral contract.

State transition testing models how events change a system's state and what actions follow. It is useful when the same user action has different effects depending on prior events, such as a repeated deep link, a retry, or a delayed response.

## Fictional example: asynchronous mobile save

A mobile client saves an article to a local collection through an asynchronous operation. For this simplified model, cancellation before completion invalidates the pending local operation. The actual remote persistence and reconciliation contract must be tested separately when a service has already committed a write.

The application must distinguish current operation IDs from obsolete ones. An old response must not modify the visible state of a newer operation.

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Pending: Save
    Pending --> Saved: Success
    Pending --> Failed: Failure
    Pending --> Idle: Cancel
    Failed --> Pending: Retry
    Failed --> Idle: Cancel
    Saved --> Idle: Remove
```

## State table

The seven named transitions below refer to events for the current operation when applicable. A dash indicates an invalid transition in this model: reject or ignore the event without changing state or starting unrelated work, according to the event's contract.

| Current state | Save | Success | Failure | Cancel | Retry | Remove |
| --- | --- | --- | --- | --- | --- | --- |
| Idle | T1: Pending | - | - | - | - | - |
| Pending | - | T2: Saved | T3: Failed | T4: Idle | - | - |
| Failed | - | - | - | T6: Idle | T5: Pending | - |
| Saved | - | - | - | - | - | T7: Idle |

## Test sequences

Start each sequence from a controlled Idle state.

| ID | Event sequence | Expected final state | Valid transitions covered |
| --- | --- | --- | --- |
| ST-01 | Save, Success, Remove | Idle | T1, T2, T7 |
| ST-02 | Save, Failure, Retry, Success | Saved | T1, T3, T5, T2 |
| ST-03 | Save, Cancel | Idle | T1, T4 |
| ST-04 | Save, Failure, Cancel | Idle | T1, T3, T6 |

Assert every intermediate state, not only the final one. Check pending indicators, available controls, operation IDs, and relevant state effects. The listed tests collectively exercise all seven modeled valid transitions and all four states if executed as designed.

For all modeled transitions, the table contains 24 state-event cells: seven valid and 17 invalid. To claim full coverage of that table, also attempt every invalid cell, using a harness if the UI cannot deliver an event. Unreachable events at a particular interface should be explicitly identified rather than silently counted as tested.

## Timing and obsolete events

A state name alone cannot distinguish two consecutive pending operations. Add a guard based on operation identity and investigate sequences such as:

1. Start operation A and hold its completion in a controlled test environment.
2. Cancel A and start operation B.
3. Deliver A's delayed success while B remains pending.
4. Verify B is still pending and the obsolete response did not create a visible saved item.
5. Complete B and verify only B's expected effect occurs.

A duplicate event, incorrect cancellation handling, or missing identity guard could explain a failure. Logs and controlled ordering are needed before identifying a confirmed cause. This model does not prescribe undoing an already committed remote transaction.

## Investigation and regression

Correlate event timestamps, operation identifiers, UI state, network responses, and persistence where authorized. Prefer a controllable event scheduler or test double to unreliable fixed sleeps. Add deterministic regression checks for the failing transition, relevant invalid events, and adjacent event sequences.

State and valid-transition coverage do not guarantee coverage of every path, timing combination, or guard. Extend the model when those dimensions affect risk.

## Checklist

- [ ] States, events, guards, and expected effects are documented.
- [ ] Valid and invalid transitions are distinguished.
- [ ] Every sequence establishes its initial state.
- [ ] Intermediate states and side effects are asserted.
- [ ] Delayed and duplicate events receive targeted tests.
- [ ] Coverage is tied to a stated model and limitations.

## References

- [ISTQB CTFL syllabus v4.0.1, section 4.2.4](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=41) — state and transition coverage. The save-operation model is original.
