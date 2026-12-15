# Permissions and system interactions

**Audience:** Mobile QA engineers. **Prerequisites:** [Lifecycle and state restoration](lifecycle-and-state-restoration.md).

Permission testing must distinguish OS authorization, actual resource availability, application policy, and server authorization. A granted camera permission does not guarantee a usable camera, and an OS permission does not grant access to another user's server records.

## Establish the platform contract

Record the OS version, app build, target SDK where applicable, installation history, permission type, and initial authorization state. Do not assume identical prompt options across platforms or resources.

Android supports temporary grants for camera, microphone, and location beginning with Android 11 (API 30). Revocation can terminate the process. Test recovery after relaunch rather than assuming a live callback. Check authorization at the point of use.

On iOS, identify the resource-specific authorization API and supported states before defining the matrix. Treat restricted access, user denial, and limited selection as distinct conditions where supported. Do not assume every resource offers the same choices.

## Fictional scenario: attaching a photo

A field-report app allows a synthetic account to attach a camera image or select an existing image. The agreed contract preserves the report draft when access is unavailable, and never uploads until the user confirms.

| ID | Condition | Expected behavior |
| --- | --- | --- |
| PM-01 | First camera use, grant access | Camera opens; draft retained |
| PM-02 | First camera use, deny access | Explain unavailable capture; draft retained |
| PM-03 | Denied access, repeat action | Appropriate recovery path; no prompt loop |
| PM-04 | Grant access in system settings | Reevaluate on return or relaunch |
| PM-05 | Revoke access in settings | No further unauthorized capture |
| PM-06 | Temporary grant expires | Reevaluate before next capture |
| PM-07 | Camera unavailable despite grant | Recoverable resource error |
| PM-08 | Cancel system photo picker | No attachment or upload |
| PM-09 | Select a photo through system picker | Only selected content is attached |
| PM-10 | Process lost during picker flow | Restore draft; reconcile pending selection safely |

Use only synthetic images. A system picker may provide scoped access without broad library permission; verify the chosen integration rather than demanding a permission prompt as evidence of correctness.

## Diagnostic procedure

1. Establish the initial OS authorization state and draft identifier.
2. Record the user action, prompt outcome, lifecycle transitions, and resource API result.
3. Compare the app's displayed state with the actual resource outcome.
4. Inspect authorized test-service records for unexpected uploads.
5. Repeat with one changed condition and record the smallest reproducible sequence.

A stale permission cache, missing lifecycle refresh, or resource initialization failure is a hypothesis until evidence distinguishes it. A screenshot of a granted permission does not establish successful resource access.

## Regression checklist

- [ ] First-use, denial, repeat request, settings recovery, and revocation are covered.
- [ ] Temporary and limited grants are tested where supported.
- [ ] Process loss and resource unavailability are separate conditions.
- [ ] Cancellation preserves unrelated user data.
- [ ] No unauthorized access or unexpected upload occurs.
- [ ] Physical-device results are distinguished from simulator results.

## References

- [Android runtime permission requests](https://developer.android.com/training/permissions/requesting) — runtime checks, temporary grants, and revocation behavior.
- [Apple developer documentation](https://developer.apple.com/documentation/) — consult the authorization API for the specific resource and supported OS version.
