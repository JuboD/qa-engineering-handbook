# Fictional case study: duplicate records after a retry

**Status:** Fictional training scenario. No production system, customer data, or real incident is represented.

**Audience:** QA engineers practicing evidence-led investigation across client, service, and persistence boundaries.

## Scenario and contract

A fictional document-sharing service promises one durable document for each confirmed logical upload. A mobile client submits an upload, displays a timeout after a delayed response, and allows the user to retry. A user then sees two documents that appear to represent the same upload.

The investigation question is not simply whether two rows exist. It is whether the client and service violated the logical-operation contract, and which mechanism explains the evidence.

### Initial report

| Field | Fictional report |
| --- | --- |
| Summary | Retrying a timed-out upload creates a second document |
| Build | Mobile candidate 3.8.0-test |
| Fixture | Synthetic account and two disposable files |
| Preconditions | Network delay can be controlled in an isolated test environment |
| Expected | One durable document for one logical upload |
| Actual | Two documents appear after retry |
| Frequency | One observed reproduction in the stipulated scenario; not a prevalence estimate |
| Impact | Potential duplicate records and user confusion; data-loss and billing implications require separate assessment |

## Evidence timeline

The following events are stipulated teaching evidence:

| Event | Observation |
| --- | --- |
| E1 | Client sends logical operation OP-42, attempt A |
| E2 | Service records document D1 for OP-42 |
| E3 | Response is delayed beyond the client timeout |
| E4 | Client retries with operation identifier OP-42, attempt B |
| E5 | Service records document D2 for OP-42 |
| E6 | Authorized fixture query returns D1 and D2 |

E6 establishes two durable records in this fictional fixture. It does not by itself prove whether the client changed request identity, the service ignored an idempotency contract, or a concurrent-write race bypassed deduplication.

## Competing hypotheses

| Hypothesis | Prediction | Discriminating check |
| --- | --- | --- |
| UI renders one record twice | Persistence query returns one record | Compare rendered list with an independent fixture query |
| Retry uses a new logical-operation key | Requests carry different operation keys | Compare sanitized request metadata for attempts A and B |
| Service does not deduplicate repeated operation keys | Same key produces two durable writes | Replay the same key in an isolated fixture and inspect write evidence |
| Concurrent attempts bypass a deduplication guard | Overlapping attempts fail while sequential attempts do not | Compare controlled sequential and overlapping requests |
| Client creates a second operation after timeout | Retry is a new operation by contract | Inspect client state transition and the documented retry contract |

Do not promote a hypothesis to a finding because its explanation sounds plausible. Record the evidence that supports and contradicts each candidate.

## Controlled investigation plan

1. **Preserve the baseline.** Record candidate build, service version, feature flags, fixture identity, and relevant timestamps. Use synthetic data only.
2. **Establish the oracle.** Query durable fixture state independently of the client list. Define whether the contract counts logical uploads, attempts, or stored objects.
3. **Capture request identity.** Compare operation identifiers, payload fingerprints, and attempt metadata after removing secrets and personal data.
4. **Separate sequential from concurrent behavior.** Run one retry only after the first attempt has completed, then repeat with controlled overlap.
5. **Exercise both timeout boundaries.** Simulate a response lost after a successful write and a failure before any write. The client cannot infer server commit state from a timeout alone.
6. **Inspect the write boundary.** With authorized service instrumentation or code review, determine whether duplicate suppression is atomic and scoped to the logical operation.
7. **Repeat the discriminating case.** Reset the fixture and repeat with the same conditions. Preserve contradictory outcomes.

Change one factor at a time where practical. If the experiment changes timing, request identity, and service version together, causal conclusions are confounded.

## Findings and causal conclusion

For this fictional case, assume the controlled evidence shows:

- Attempts A and B carry the same logical-operation identifier.
- The first attempt commits D1 before its response is delayed.
- The second attempt overlaps the first attempt's completion path.
- Service inspection shows that the deduplication check and record creation are not atomic.
- Repeated overlapping attempts create D1 and D2, while sequential replay returns the existing result.

**Confirmed within the stipulated fixture:** The service's non-atomic deduplication path permits two writes for one logical operation under overlapping attempts.

**Not established:** The frequency of this race in production, the number of affected users, or whether every duplicate report has the same cause. Those claims require separate authorized evidence.

The causal mechanism is the non-atomic check-and-create sequence. The timeout is a trigger condition, not the underlying service defect. The retry behavior exposes the mechanism; it is not necessarily incorrect if the contract permits safe retries.

## Correction and verification strategy

A proposed correction is an atomic idempotency boundary: the service must ensure that concurrent requests for the same logical operation converge on one durable outcome. The exact implementation may use a uniqueness constraint, transactional coordination, or another mechanism appropriate to the architecture. Do not prescribe a particular database design without inspecting system requirements and failure semantics.

| ID | Test condition | Expected result |
| --- | --- | --- |
| DUP-01 | First request commits; response is delayed; same-key retry follows | One durable record and a consistent retry result |
| DUP-02 | Same-key requests arrive concurrently | One logical durable outcome |
| DUP-03 | First request fails before commit; same-key retry follows | Retry can complete once; no phantom success |
| DUP-04 | Commit succeeds but response is lost | Retry returns or resolves the committed outcome |
| DUP-05 | Same payload submitted with a different logical key | Distinct operation according to product contract |
| DUP-06 | Same key is reused with a materially different payload | Explicit contract-defined rejection; no silent data substitution |
| DUP-07 | Service restarts during the operation | Idempotency behavior remains consistent across recovery |
| DUP-08 | Client retries after app background/foreground transition | No unintended new logical operation |
| DUP-09 | Two different users submit equivalent content | No cross-account deduplication or data disclosure |
| DUP-10 | Retention window for idempotency records expires | Behavior matches documented expiry and replay policy |

Use a deterministic scheduler or test harness to control overlap. Avoid timing-only tests based on arbitrary sleeps. Assert durable state, response consistency, ownership, and observable UI behavior separately.

## Release and prevention checklist

- [ ] Original failure is reproducible on a recorded baseline.
- [ ] Independent persistence evidence confirms the duplicate outcome.
- [ ] Request identity and retry semantics are documented.
- [ ] Competing hypotheses have discriminating evidence.
- [ ] Confirmed mechanism is distinguished from trigger and contributing conditions.
- [ ] Correction is tested for sequential and concurrent retries.
- [ ] Pre-commit and post-commit timeout boundaries are covered.
- [ ] Distinct logical operations remain distinct.
- [ ] Account isolation and payload mismatch behavior are verified.
- [ ] Unexecuted tests and residual risks are recorded for the release owner.
- [ ] Regression coverage is maintained with the relevant service contract.

## Investigation handoff template

| Field | Record |
| --- | --- |
| Contract and outcome oracle | |
| Baseline build and service version | |
| Synthetic fixture and cleanup | |
| Timeline and evidence references | |
| Competing hypotheses | |
| Discriminating experiment | |
| Confirmed findings | |
| Unresolved questions | |
| Correction and change reference | |
| Confirmation results | |
| Regression results and exclusions | |
| Residual risk and decision owner | |

## Related guides

- [Evidence collection and defect isolation](evidence-collection-and-defect-isolation.md)
- [Defect reporting and severity assessment](defect-reporting-and-severity.md)
- [Root-cause verification and regression design](root-cause-verification-and-regression-design.md)
- [Test oracles and invariants](../02-test-design-techniques/test-oracles-and-invariants.md)
- [State transition testing](../02-test-design-techniques/state-transition-testing.md)

## References

- [OpenTelemetry logs data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/) — event and observation timestamps and trace context fields.
- [OpenTelemetry trace API](https://opentelemetry.io/docs/specs/otel/trace/api/) — trace and span context concepts.

The scenario, evidence, conclusions, and test cases are original fictional training material.
