# Form validation and submission

**Audience:** QA engineers testing browser forms and their service integration. **Prerequisites:** a documented input and submission contract, synthetic accounts, and authorized access to test diagnostics.

Browser constraints improve interaction feedback but are not a security boundary. The service must independently validate submitted data and enforce authorization. Test native browser behavior, application-level validation, and service-side outcomes as distinct layers.

## Submission mechanisms

The HTML standard distinguishes ordinary submission, which normally performs interactive constraint validation, from the direct form submission method.

| Mechanism | Relevant behavior |
| --- | --- |
| Activate a submit button | Normally validates eligible controls and dispatches a submit event if validation succeeds |
| Call form.requestSubmit() | Uses the normal submission procedure, including applicable validation |
| Call form.submit() | Skips interactive constraint validation and the submit event |
| Set novalidate on the form | Disables interactive constraint validation for submission |

Application code can intercept submission, and a submitter can override validation settings. Inspect the actual implementation rather than assuming every form follows the default browser path.

## Fictional scenario: reservation quantity

A reservation form accepts an integer quantity from 1 through 5. The service must reject invalid quantities without creating a reservation. Assume an authenticated synthetic account and sufficient inventory. A retry using the same logical operation identifier must not create another reservation under the agreed service contract.

| Test | Input or condition | Expected outcome |
| --- | --- | --- |
| FV-01 | Empty required field | Normal UI submission blocked; no reservation |
| FV-02 | 0 | Rejected; no reservation |
| FV-03 | 1 | Exactly one reservation for one unit |
| FV-04 | 5 | Exactly one reservation for five units |
| FV-05 | 6 | Rejected; no reservation |
| FV-06 | 1.5 | Rejected; no reservation |
| FV-07 | Invalid quantity submitted directly to authorized test API | Service rejects; no reservation |
| FV-08 | Confirmation lost after service commits | Reconcile authoritative state before retry |
| FV-09 | Repeat same operation identifier | No additional reservation |

Reset fixtures between independent cases. For FV-08 and FV-09, retain the operation identity and inspect the authoritative record count. A disabled submit button is not proof of duplicate prevention.

## Investigation procedure

Compare the displayed field value, native validity state, serialized request, service response, and resulting record. Inspect whether a field was disabled, omitted, normalized, or transformed before submission. Capture the submission mechanism and whether the application's event handler executed.

If the browser accepts a value the service rejects, determine whether the two layers intentionally enforce different rules. If the service accepts an invalid value, confirm the actual contract and stored result before attributing the defect to missing validation.

Use only synthetic data and authorized endpoints. Remove session tokens and personal data from shared diagnostic artifacts.

## Regression checklist

- [ ] Required, optional, empty, malformed, and boundary values are covered.
- [ ] Keyboard submission and pointer activation follow the intended contract.
- [ ] Error messages identify the affected fields and allow correction.
- [ ] Service validation and authorization are checked independently of the UI.
- [ ] Slow responses, repeated submissions, and ambiguous completion are tested.
- [ ] Successful correction clears stale errors and preserves appropriate input.
- [ ] Rejected operations do not create unauthorized or invalid records.

## References

- [WHATWG HTML forms](https://html.spec.whatwg.org/multipage/forms.html) — submission methods and client validation.
- [WHATWG form control infrastructure](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html) — constraint validation.
- [Test oracles and invariants](../02-test-design-techniques/test-oracles-and-invariants.md) — independent outcome assertions.
