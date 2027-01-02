# Service Virtualization, Dependency Failures, and Backend Test Environments

## Purpose

A timeout tells an API caller it did not receive a usable answer within its deadline. It does not tell the caller whether the dependency performed the operation. Reliable backend testing must reproduce failure conditions deliberately and inspect both the client-visible result and the resulting business state.

This guide uses a fictional seat-reservation service and synthetic data. Its operation keys, retry limits, time budgets, and responses are example requirements, not universal API behavior.

## 1. Select the right test boundary

Identify which component is under test, its external dependencies, and the behavior that must be observable. Substitute only the dependency needed for the experiment.

| Test double or environment | Useful for | Does not establish |
| --- | --- | --- |
| In-process stub | Deterministic outputs, validation and error branches | Network behavior or actual provider compatibility |
| Interaction mock | Calls, arguments, forbidden calls, retry count | Real service behavior or persistence |
| Stateful fake | State transitions, repeat calls and synthetic business invariants | Full provider implementation fidelity |
| Virtual HTTP service | Timeout handling, response parsing, transport and dependency recovery | Actual provider availability, infrastructure or performance |
| Provider sandbox | Real integration protocol, authentication and contract compatibility | Production capacity or complete failure coverage |

These terms overlap between tools; describe the fixture's observable behavior rather than assuming its name establishes fidelity. For example, a virtual service may return scripted responses, track state and expose a request journal.

Keep contract checks against a real authorized sandbox separate from fault-injection coverage. A passing virtual-service test is not evidence that the real dependency implements the same behavior.

## 2. Establish the dependency contract

Record:

- Operation and version, request/response schemas, credentials scope and allowed destinations.
- Per-attempt timeout, overall operation deadline, maximum attempts, backoff and retryable conditions.
- Idempotency rules, operation-key scope and lifetime, and repeated-request behavior.
- Whether a failed response guarantees no state change, or the outcome may be unknown.
- Expected fallback, recovery, reconciliation and any terminal user-facing state.
- Observable evidence: request journal, correlation ID, operation key, authoritative business record or equivalent test oracle.

[RFC 9110 section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) distinguishes idempotent HTTP method semantics from arbitrary non-idempotent requests. Do not assume a POST is safe to repeat just because the first attempt timed out. Establish the application-level contract and test it.

## 3. Design targeted faults

Change one failure variable at a time before combining failures. Start with a healthy control in the same environment.

| Fault | Example stimulus | What to inspect |
| --- | --- | --- |
| Slow response | Fixed delay beyond the attempt deadline | Actual attempts, total budget and recovery |
| Service unavailable | Scripted 503 with and without applicable retry guidance | Retry policy, fallback and visible failure |
| Transport disruption | Reset connection or truncate response in an authorized fixture | Unknown outcome, partial parsing, duplicate side effects |
| Contract mismatch | Wrong type, missing required field or unexpected content type | Validation, error handling and absence of silent success |
| Partial dependency success | First operation writes but response is lost | Idempotency, reconciliation and final state |
| Persistent failure followed by recovery | Keep dependency unhealthy, then restore it | Bounded attempts, recovery, and circuit behavior if specified |

Use virtual-service fault mechanisms suited to the transport. For instance, [WireMock fault simulation](https://wiremock.org/docs/simulating-faults/) supports configured response delays and malformed response behaviors, and [stateful scenarios](https://wiremock.org/docs/stateful-behaviour/) provide controllable state transitions and reset operations. A delayed response by itself does not prove a business write occurred. Build a separate ledger or equivalent observation to distinguish the write from the delay.

## 4. Worked example: reserve one seat

### Example contract

- One seat remains at the beginning of each independent scenario.
- The client submits a reservation with a stable operation key; repeated equivalent requests under the same key resolve to the same reservation.
- One attempt has a 200 ms timeout; at most one retry is permitted, with a 600 ms total operation budget including backoff.
- A completed reservation reduces available stock exactly once.
- If the outcome cannot be established, the caller exposes the contract's pending or unknown state and reconciles it instead of presenting a definite failure or success.

Use three independent observations: client output, dependency attempt journal and reservation ledger. The ledger is fixture-owned business state, not the count of successful-looking HTTP responses.

### Test matrix

Reset stock, journal, scenario state and ledger before each case. Allocate separate operation keys for unrelated trials; preserve the same key across attempts within one trial.

| Case | Fault configuration | Expected attempt and state evidence |
| --- | --- | --- |
| Healthy control | First response completes under budget | One attempt, one reservation, stock zero |
| Pre-write timeout, recovery | First attempt times out without a write; second succeeds | Two attempts under the same key; only second writes; stock zero |
| Post-write timeout, recovery | First attempt records a reservation, then delays its response beyond the deadline | Retry resolves the original ID; one committed reservation; stock zero |
| Persistent unavailable | Both attempts return a documented no-write failure | At most two attempts; zero reservations; stock one; no success |
| Persistent unknown | First attempt commits, responses remain unavailable | Bounded attempts; one reservation; stock zero; unknown/pending until reconciliation |
| Different operation control | After one successful reservation, send a new key | No additional reservation; out-of-stock result according to contract |

For the post-write cases, explicitly synchronize the fixture so the ledger records the write before the response is delayed; log that order with fixture events. For the pre-write case, suppress or cancel the first write deterministically so a late first request cannot accidentally contaminate the scenario. A third useful variation permits the first request to finish late while the retry is in flight: both requests must still respect the one-reservation-per-key invariant.

### Illustrative evidence

| Event | Pre-write timeout | Post-write timeout |
| --- | --- | --- |
| Attempt 1 accepted | Key K1 | Key K2 |
| Ledger before timeout | Empty | Reservation R2 recorded |
| Client deadline reached | No response | No response |
| Attempt 2 | Creates R1 | Resolves R2 |
| Final ledger | R1 only | R2 only |

The identical caller-visible timeout does not establish an identical cause. The independent ledger distinguishes the conditions. No measured timing or observed production result is claimed by this fictional trace.

## 5. Validate retry and recovery behavior

- Verify the same operation key on every retry and reject conflicting payload reuse according to the contract.
- Count downstream attempts independently; a single client request may cause retries at several layers.
- Measure elapsed time using a monotonic clock where available. Allow reasonable tolerance for runner scheduling rather than asserting an exact sleep duration.
- If the service provides a circuit breaker, test its configured opening threshold, calls suppressed while open, limited recovery probes and return to normal. Do not assume universal thresholds or a circuit breaker is implemented.
- Verify the final invariant, not merely an HTTP 200 or a success notification.
- Test recovery and any reconciliation endpoint with separately controlled states and bounded polling. Never use an unbounded loop until a desired answer appears.

For more detail, see [data integrity, concurrency and idempotency](data-integrity-transactions-concurrency-and-idempotency.md) and [asynchronous APIs and eventual consistency](asynchronous-apis-queues-and-eventual-consistency.md).

## 6. Keep the backend test environment reliable

Make failure injection explicit, repeatable and isolated.

- Pin the contract and fixture revision; record the dependency routing and feature flags.
- Use synthetic accounts, keys and business records. Keep credentials and production traffic out of fixtures and journals.
- Use distinct scenario IDs or isolated test instances for parallel execution; shared mutable fixtures can create false failures.
- Reset state and fault rules after each test, including teardown after failure.
- Fail fast if the configured virtual dependency is not actually the destination; do not silently fall back to a live provider.
- Compare representative responses with documented contracts and an authorized sandbox. Update fixtures when the contract changes.
- Avoid sending uncontrolled faults into a shared or production environment. Real dependency testing requires an agreed test scope and appropriate isolation.

## 7. Record evidence and assess coverage

A defect report should include application build, fixture revision, dependency route, injected condition, client request and correlation IDs, operation key, sequence of attempts, configured and observed time budget, fault activation evidence, ledger state, actual outcome and control result. Redact sensitive fields before sharing.

State the scope of the finding: a virtual-service result verifies caller behavior under the simulated condition, not provider parity or production reliability. A failure to activate the planned fault invalidates the experiment; repeat with a controlled fixture before attributing it to the caller.

### Release review checklist

- [ ] Healthy control and fault activation were verified.
- [ ] Before-write and after-write timeouts were tested separately.
- [ ] Attempts and total deadline were bounded by the declared policy.
- [ ] Business state and idempotency were inspected independently.
- [ ] Persistent failure and recovery behavior matched the contract.
- [ ] Fixtures were isolated, reset and free of production data.
- [ ] Sandbox compatibility and any remaining coverage limitations were documented.

Return to the [Chapter V index](README.md).
