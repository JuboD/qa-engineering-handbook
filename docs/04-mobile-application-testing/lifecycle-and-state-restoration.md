# Lifecycle and state restoration

**Audience:** Mobile QA engineers investigating interruptions and data loss. **Prerequisites:** [mobile platform architecture](mobile-platform-architecture.md).

A return to the foreground is not necessarily a fresh launch. Distinguish UI recreation, process replacement, and durable data recovery. Test each independently because a successful resume from memory does not establish recovery after process loss.

## Lifecycle model

| Event | Diagnostic distinction |
| --- | --- |
| Temporary interruption | UI may lose interaction focus without losing its process |
| Background and return | Existing process may resume, or a replacement may be required |
| Configuration change | Android may recreate an activity without replacing its process |
| System process reclamation | In-memory state is lost; recovery depends on saved or durable state |
| Explicit dismissal or force stop | Separate user-driven scenario with different platform semantics |

For scene-enabled UIKit apps, inspect the relevant scene rather than assuming all windows share a lifecycle. Android activity visibility and interaction focus can differ in multi-window mode. Do not assume termination callbacks will always provide an opportunity to save user data.

## Define the restoration contract

| State category | Fictional reader app policy |
| --- | --- |
| Scroll position | Restore after system recreation when the article remains available |
| Search query | Restore after temporary interruption; clear on explicit screen dismissal |
| Confirmed draft | Persist across process loss and relaunch |
| Pending synchronization | Reconcile using a stable logical operation ID |
| Account-scoped content | Never restore into another account's session |

Android ViewModel state can survive configuration recreation but not process death. Saved-state mechanisms and durable storage have different lifetimes. The expected behavior must follow the product contract, including exceptions for sensitive content.

## Fictional test sequences

Start each case with a synthetic account, known article, and recorded build and device. Reset the fixture between cases.

| ID | Sequence | Expected outcome |
| --- | --- | --- |
| LC-01 | Scroll, switch apps, return | Same article and position |
| LC-02 | Enter query, rotate supported Android screen | Query restored after recreation |
| LC-03 | Confirm draft, background, reclaim process, reopen | Confirmed draft restored |
| LC-04 | Start sync, background, complete remote write, return | One logical write; accurate sync state |
| LC-05 | Start refresh, switch account, deliver old response | No old-account content |
| LC-06 | Open supported second window, navigate independently | Window-specific navigation preserved |
| LC-07 | Lock and unlock during pending operation | Safe recovery without duplicate operation |
| LC-08 | Explicitly dismiss search, reopen | Query cleared according to policy |
| LC-09 | Restore article that is no longer accessible | Safe fallback without restricted content |
| LC-10 | Repeat background and return cycles | No duplicate observers or visible records |

For LC-03, verify process identity actually changed. Android's developer option to destroy activities is useful for recreation testing but is not proof of process-death recovery. A force-stop test is not a substitute for ordinary system reclamation. On iOS, manual termination and relaunch can test durable recovery but do not reproduce every system-driven lifecycle path. Use an authorized harness or record the limitation if the intended event cannot be induced reliably.

## Controlled investigation

For a missing draft, record the confirmation event, persistence result, process identity before and after the interruption, restored record ID, and rendered state. Compare a normal resume with a verified process replacement. A missing write, incorrect restore key, or stale account context is a hypothesis until supported by evidence.

For duplicated synchronization, distinguish a logical operation from its transport attempts. A timeout or process interruption does not prove that a remote write failed. Reconcile authoritative state before retrying according to the actual idempotency contract.

Use event-driven synchronization in automated tests instead of assuming a fixed delay guarantees a lifecycle transition. Capture logs before resetting the test fixture.

## Checklist

- [ ] Resume, recreation, process loss, and explicit dismissal are separate cases.
- [ ] Process or window identity is recorded where applicable.
- [ ] Restoration expectations distinguish transient and durable state.
- [ ] Pending operations reconcile without unintended duplicate effects.
- [ ] Account isolation is preserved during restoration.
- [ ] Unreproducible lifecycle conditions are reported as coverage gaps.

## Related topics

- [State transition testing](../02-test-design-techniques/state-transition-testing.md).
- [Network behavior testing](../03-web-application-testing/network-behavior-testing.md).

## References

- [Apple UIKit lifecycle documentation](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle).
- [Android activity lifecycle](https://developer.android.com/guide/components/activities/activity-lifecycle).
- [Android UI state preservation](https://developer.android.com/topic/libraries/architecture/saving-states).
