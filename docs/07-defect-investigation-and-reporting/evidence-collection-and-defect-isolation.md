# Evidence collection and defect isolation

**Audience:** QA engineers investigating failures across client, service, and persistence boundaries.

## Establish the failure

Record the expected behavior and its source, the observed result, the build and configuration, the initial state, and the smallest known reproduction sequence. If the expected behavior is disputed, record that uncertainty rather than treating a preference as a confirmed defect.

Preserve the original evidence in an authorized location before resetting the environment. Collect only what is necessary. Remove credentials, session tokens, personal data, and confidential payloads from shared extracts. Do not publish production logs.

## Correlate evidence

| Evidence | Question it answers | Limitation |
| --- | --- | --- |
| Screen recording | What did the user observe? | Does not establish server state |
| Client log | What did the client report? | Instrumentation may omit events |
| Request and response | What crossed the observed boundary? | Response may not prove durable state |
| Service trace | Which instrumented operations participated? | Sampling or missing propagation can hide operations |
| Authorized state query | What state exists at the time of inspection? | Later changes may obscure earlier state |

The OpenTelemetry log model distinguishes source event time from collection observation time. It also supports optional trace and span identifiers for correlation. Preserve both timestamps when available and record the time zone. Clock differences, buffering, and delayed export can make timestamp sorting misleading. Missing telemetry does not establish that an operation never happened.

Use a business operation identifier to associate retries when the application provides one. Do not assume a trace identifier is an idempotency key or that every retry shares a trace.

## Controlled isolation

1. Establish a baseline using a known build and a synthetic fixture.
2. Reproduce the symptom and capture evidence before changing conditions.
3. List competing hypotheses and the observation that would weaken each.
4. Change one relevant condition at a time where practical; reset the fixture between attempts.
5. Repeat the discriminating experiment and record successes, failures, and blocked attempts.
6. Narrow the suspected boundary and request missing evidence from the responsible team.
7. Verify the proposed correction against the original failure and neighboring risks.

A correlation or a successful workaround is not sufficient to establish a root cause. When an experiment changes several variables, document the confounding factors.

## Fictional example: duplicate document after retry

A synthetic document-sharing application promises one durable document per confirmed logical upload. A tester observes two documents after a timeout and retry. The following evidence is invented for instruction, not collected from a real system.

| Event | Evidence |
| --- | --- |
| E1 | Client sends logical operation OP-42, attempt A |
| E2 | Service records a successful write for document D1 |
| E3 | Client reports timeout waiting for attempt A |
| E4 | Client retries OP-42, attempt B |
| E5 | Service records a successful write for document D2 |
| E6 | Authorized fixture query returns D1 and D2 for OP-42 |

The fixture query confirms two durable records in this example. It does not establish why the service accepted both writes.

| Hypothesis | Discriminating experiment |
| --- | --- |
| UI duplicates a single record | Compare independent fixture query with rendered list |
| Client changes operation identity on retry | Inspect sanitized operation identifiers at both request boundaries |
| Service fails to deduplicate the same operation | Repeat with identical operation identity and inspect authorized write evidence |
| Concurrent attempts bypass a guard | Compare sequential retries with controlled overlapping attempts |

E6 weakens the UI-only explanation. E1 and E4 suggest stable operation identity at the client, but service-boundary evidence is still needed. A missing uniqueness constraint, incorrect deduplication scope, and a race are possible mechanisms, not confirmed findings.

For the fix, test both a lost response after a successful write and a failure before any write. Also verify that two intentionally distinct uploads remain distinct. Use isolated fixtures and clean them up after execution.

## Investigation record

| Field | Entry |
| --- | --- |
| Expected contract and source | |
| Observed symptom and impact | |
| Build, environment, and fixture | |
| Reproduction and attempt counts | |
| Evidence references and time window | |
| Hypotheses and discriminating tests | |
| Confirmed findings and remaining uncertainty | |
| Fix verification and regression coverage | |

## Review checklist

- [ ] Expected behavior is sourced or explicitly disputed.
- [ ] Evidence is authorized, minimized, and sanitized.
- [ ] Correlation identifiers and timestamp limitations are recorded.
- [ ] Hypotheses are separated from confirmed observations.
- [ ] Reproduction and counterexamples are documented.
- [ ] Fix verification includes the original symptom and adjacent risks.

## Related guides

- [Test oracles and invariants](../02-test-design-techniques/test-oracles-and-invariants.md)
- [Network behavior testing](../03-web-application-testing/network-behavior-testing.md)

## References

- [OpenTelemetry logs data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/)
- [OpenTelemetry logging and correlation](https://opentelemetry.io/docs/specs/otel/logs/)
