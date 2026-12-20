# Defect reporting and severity assessment

**Audience:** QA engineers and engineering teams responsible for defect triage and release decisions.

A defect report is a decision record and a reproducible investigation handoff, not merely a description of an undesirable screen. Report the observable failure even when its underlying cause remains unknown.

## Establish the failure

Identify the expected behavior from an agreed requirement, invariant, or validated baseline. If the contract is ambiguous, label the observation as requiring clarification rather than inventing an expectation. Record the exact candidate build, environment, account role, relevant configuration, and starting state.

Use the smallest sequence that preserves the failure. Include timing or interruption conditions when they are necessary. For intermittent behavior, record observed failures and total controlled attempts, including successful attempts. A small sample is not an estimate of production prevalence.

## Reusable report structure

| Field | Guidance |
| --- | --- |
| Summary | Component, triggering condition, observable failure |
| Environment | Build, OS or browser, backend, flags, device and role |
| Preconditions | Required fixture, permissions and starting state |
| Reproduction | Ordered actions and necessary timing conditions |
| Expected | Observable outcome and source of the expectation |
| Actual | Observable outcome, including durable effects if checked |
| Frequency | Failures and attempts under stated conditions |
| Evidence | Sanitized logs, timestamps, recordings and correlation IDs |
| Impact | Affected workflow, scope, recoverability and workaround |
| Assessment | Proposed severity, priority and rationale |
| Investigation | Confirmed observations, hypotheses and unknowns |
| Verification | Candidate fix, confirmation test and regression scope |

Attach only authorized evidence. Remove credentials, personal data and unrelated records; use restricted reporting channels for sensitive security or privacy findings.

## Severity and priority

Severity describes the consequence of the defect; priority describes the urgency of addressing it. ISTQB distinguishes these attributes in its defect management guidance. The following scale is an illustrative team policy, not a universal standard.

| Severity | Illustrative criterion |
| --- | --- |
| Critical | Severe irreversible harm, material data loss or major security exposure |
| High | Essential workflow unavailable or materially incorrect without acceptable recovery |
| Medium | Significant degradation with a viable workaround or limited impact |
| Low | Minor presentation or usability issue without material workflow impact |

Assess the consequence, affected population, duration, recoverability and confidence separately. Do not lower severity solely because reproduction is intermittent. Do not infer population-wide impact from one test account. A release blocker is a release decision, not necessarily a severity label.

Priority may change with rollout timing, exposure, mitigation, dependencies or contractual obligations. For example, a minor incorrect promotional label may need immediate correction before a campaign, while a high-impact defect confined to a disabled feature may be scheduled before that feature is enabled. Record the mitigation and its owner; reassess if exposure changes.

## Fictional worked report

All details below are invented for training; no test was executed.

**Summary:** Draft editor loses unsaved text after returning from a system permission dialog.

**Environment:** Fictional mobile build 2.4.0-test, supported OS, synthetic account, camera permission initially undecided.

**Preconditions:** Create a new draft containing the text Sample note. The product contract requires draft text to survive permission dialogs.

### Reproduction

1. Open the draft editor and enter Sample note.
2. Select Add photo and deny the camera permission request.
3. Return to the editor without leaving the draft.

**Expected:** The original text remains available and the editor offers an appropriate permission recovery path.

**Actual (illustrative):** The editor returns with an empty text field. Whether the original draft exists in persistent storage is unknown.

**Frequency:** Not measured; this is a fictional example.

**Proposed severity:** High if the loss is irreversible and affects a core editing workflow; reassess if recovery is demonstrated.

**Priority:** Triage before release if the affected path is enabled. Confirm exposure and available mitigation.

**Hypothesis:** The permission callback may recreate editor state. This is not a confirmed root cause. Compare permission grant and denial, inspect lifecycle evidence, and check persisted draft state before attributing the defect.

## Triage and closure

- Search for existing reports with the same failure and conditions. Link duplicates without discarding distinct evidence.
- Agree on ownership, classification, urgency and any release mitigation.
- Preserve the original failure evidence when updating the report.
- Confirm the fix on the identified candidate using the original reproducer.
- Test related state transitions, permission outcomes and recovery paths to detect regressions.
- Record the actual verification result and unresolved limitations before closure.

A successful confirmation test does not establish that every related regression test passed. A deferred issue is not a verified fix. If a failure recurs, reopen or link a new report according to the team's workflow and preserve the build-specific evidence.

## Review checklist

- [ ] The title describes an observed failure rather than an unverified cause.
- [ ] Expected behavior has a defensible source.
- [ ] Preconditions and environment allow independent reproduction.
- [ ] Frequency and affected scope are not overstated.
- [ ] Severity and priority have separate rationales.
- [ ] Evidence is sanitized and access is appropriate.
- [ ] Confirmation and regression criteria are recorded.

## Related guides

- [Evidence collection and defect isolation](evidence-collection-and-defect-isolation.md)
- [Risk-based testing](../01-quality-engineering-foundations/risk-based-testing.md)
- [Test oracles and invariants](../02-test-design-techniques/test-oracles-and-invariants.md)

## Reference

- [ISTQB Testing Body of Knowledge: defect management](https://tbok.istqb.org/search?q=defect+report), CTFL v4.0.1 section 5.5. The report structure, severity policy and worked example above are original handbook material.
