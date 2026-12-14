# Mobile platform architecture

**Audience:** QA engineers testing native, cross-platform, or hybrid mobile applications. **Prerequisites:** access to authorized test builds and synthetic accounts.

A mobile feature spans several boundaries: presentation, navigation, application state, platform services, local storage, and remote services. Identify which component owns the behavior before deciding where to test it.

## Platform distinctions

| Dimension | iOS | Android |
| --- | --- | --- |
| UI lifecycle | UIKit scenes or app delegate; framework-specific abstractions | Activity lifecycle; framework-specific abstractions |
| UI multiplicity | Multiple scenes where supported | Multiple activities or windows where supported |
| State ownership | Scene, process, persistent store, or service | Activity, process, persistent store, or service |
| Diagnostics | Xcode and device logs | Android Studio and Logcat |
| Test environments | Simulator and physical devices | Emulator and physical devices |

These are diagnostic categories, not equivalent API mappings. For example, a scene becoming inactive does not necessarily mean the entire iOS process stops executing. On Android, an activity can be recreated without a new process. A cross-platform framework may expose its own lifecycle events; correlate them with native events when investigating discrepancies.

## Build an environment matrix

Record the actual application version and build, OS version, device model, architecture, distribution channel, account configuration, and relevant feature flags. For Android, also capture manufacturer and target SDK where known. For iOS, capture the supported scene configuration where relevant.

| Environment | Primary purpose | Limitation |
| --- | --- | --- |
| Simulator or emulator | Repeatable UI and controlled configuration tests | Does not establish physical hardware behavior |
| Physical supported baseline device | Representative integration and system interaction | One model cannot represent all supported devices |
| Physical constrained device | Memory, storage, and resource pressure | Results depend on actual device conditions |
| Supported tablet or multi-window device | Window resizing and independent UI state | Only applicable when supported by the product |

Select actual versions from the product support policy and risk profile. Do not treat this illustrative matrix as a market-share recommendation.

## Fictional example: saved article screen

A reader application displays a saved article from a local database and synchronizes it with a remote account. The contract requires a locally confirmed save to survive process loss and prohibits displaying another account's saved content.

| ID | Scenario | Expected evidence |
| --- | --- | --- |
| MP-01 | Open article with an empty local cache | Correct account-scoped service data |
| MP-02 | Save and reopen without connectivity | Locally confirmed article remains available |
| MP-03 | Switch account while a refresh is pending | Old account response cannot populate new account UI |
| MP-04 | Open two supported windows | Each window retains its own navigation state |
| MP-05 | Reopen after process loss | Durable saved data is restored |
| MP-06 | Service rejects synchronization | Accurate local and remote sync status |

Use distinct synthetic article IDs and accounts. The expected results are fictional product requirements, not universal OS guarantees.

## Diagnostic isolation

Capture the visible symptom, build, device, OS, timestamps, process and window identifiers where available, account scope, and operation correlation IDs. Compare the same operation at the UI, local persistence, and service boundaries. Redact tokens, personal data, and private URLs before sharing logs.

If a saved article disappears, a failed database write, incorrect account filter, stale response, or UI reconstruction defect may explain the symptom. Establish whether the record exists in the authoritative store before attributing the failure to rendering or persistence.

## Checklist

- [ ] Supported devices and versions are documented.
- [ ] Native and framework lifecycle boundaries are identified.
- [ ] Simulator results are not substituted for hardware-dependent verification.
- [ ] Account and window state are isolated as required.
- [ ] Evidence distinguishes UI, persistence, and service outcomes.
- [ ] Confirmed defects receive regression coverage at the relevant boundary.

## References

- [Apple UIKit lifecycle documentation](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle).
- [Android activity lifecycle](https://developer.android.com/guide/components/activities/activity-lifecycle).
- [Android UI state preservation](https://developer.android.com/topic/libraries/architecture/saving-states).
