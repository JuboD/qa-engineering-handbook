# Data integrity, transaction, concurrency, and idempotency testing

## Purpose

Verify that API operations preserve business invariants when requests fail, overlap, repeat, or cross transaction boundaries. A successful HTTP response is not sufficient evidence of durable correctness: inspect the authoritative persisted state and relevant side effects.

This guide uses a fictional order-and-inventory service. Adapt all expected outcomes to the system's documented contract, database, and consistency model.

## Scope and safety

Use an isolated non-production environment, synthetic records, and controlled concurrency. Do not run destructive race tests against production or shared customer data. Record the database engine and version, isolation level, schema revision, service build, and relevant feature flags. Database behavior differs by engine and configuration; PostgreSQL-specific examples below are labeled as such.

## 1. Define invariants before tests

Write business invariants in observable terms. Examples for a fictional order service:

- An order's total equals the sum of its accepted line items and applicable adjustments.
- A successful reservation never makes available inventory negative.
- A rejected transaction leaves no partial order, reservation, or ledger entry.
- A single logical payment command creates at most one effective charge.
- Every committed state transition has the expected audit or outbox record.
- A tenant-scoped operation cannot mutate another tenant's records.
- A response that reports success corresponds to the durability guarantee promised by the API.

Distinguish invariants from implementation assumptions. “The service uses a row lock” is an implementation detail; “two concurrent reservations cannot oversell the final unit” is an externally testable invariant.

## 2. Transaction boundaries and atomicity

Identify the complete unit of work and every persistent side effect it owns. Include database rows, inventory reservations, ledger entries, outbox messages, and workflow state where applicable.

| Scenario | Stimulus | Required observation |
|---|---|---|
| Normal commit | Submit valid order | All required records become visible consistently |
| Validation failure | Submit invalid line item | No partial order or reservation remains |
| Mid-transaction failure | Inject an approved test failure after one write | Transaction rolls back all writes in its atomic boundary |
| Commit succeeds, response lost | Terminate the test client after server commit | Reconcile by operation identity; retry must not duplicate the effect |
| Constraint conflict | Submit duplicate business key | One valid outcome; no silent overwrite |
| Multi-service workflow | Fail a downstream step after local commit | Documented compensation or pending state is observable |

A database transaction does not automatically make a multi-service workflow atomic. For workflows spanning services, test the documented saga, compensation, outbox/inbox, or reconciliation behavior rather than assuming a distributed transaction exists.

### Failure-injection discipline

Use a deterministic test hook, disposable database, or controlled dependency stub. Place the failure at a known boundary and capture the operation identifier. After the request, inspect every participating store and asynchronous channel. Do not infer rollback merely from a 5xx response.

## 3. Isolation and concurrent updates

Design concurrent tests around a specific anomaly or invariant, not just high request volume.

| Pattern | Example risk | Test approach |
|---|---|---|
| Lost update | Two clients read quantity 10 and each writes 9 | Synchronize reads, then issue overlapping updates; verify versioning or atomic update behavior |
| Write skew | Two transactions each observe a shared condition and update different rows | Coordinate both reads before either commit; assert the cross-row invariant |
| Double reservation | Two orders compete for the last item | Start both reservations behind a barrier; exactly one may consume the final unit |
| Duplicate creation | Two requests use the same external reference | Submit concurrently; enforce the documented uniqueness outcome |
| Stale write | Client updates an obsolete representation | Exercise ETag/version preconditions or documented conflict handling |
| Deadlock | Transactions acquire resources in conflicting order | Use a bounded, controlled fixture; verify safe failure and retry policy |

Record the isolation level and relevant locking/version strategy. A test that passes under a local single-connection setup does not establish behavior under concurrent production-like access.

### PostgreSQL-specific notes

PostgreSQL documents distinct visibility behavior for Read Committed, Repeatable Read, and Serializable. Under Serializable, a transaction may be aborted with SQLSTATE `40001` to prevent a serialization anomaly. Applications must be prepared to retry the complete transaction when the documented policy permits it. Deadlocks use SQLSTATE `40P01`; retry policy must distinguish transient concurrency errors from persistent business or constraint failures.

Do not generalize PostgreSQL behavior or SQLSTATE details to other database engines. Consult the target engine's official documentation.

## 4. Idempotency and retry behavior

Separate HTTP method semantics from application-level idempotency.

RFC 9110 defines PUT, DELETE, and safe methods as idempotent in terms of their intended server effect. A client should not automatically retry a non-idempotent request unless it can establish that the operation is safe to repeat or that the original request was not applied.

For application commands such as creating a payment or placing an order, define the idempotency contract explicitly:

- Key scope: principal, tenant, operation, and time window.
- Payload binding: whether reuse with a different payload is rejected.
- Concurrent duplicate behavior: one execution and a consistent replay result.
- Persistence: how long the key and outcome remain available.
- Failure semantics: which failures are cached, retried, or eligible for a new attempt.
- Response replay: whether the original status and body are returned or a documented equivalent.
- Side effects: exactly which business effects must occur at most once.

Do not assume an idempotency header exists or is standardized for every API. Test the service's documented mechanism.

### Retry test matrix

| ID | Scenario | Expected assertion |
|---|---|---|
| IDEM-01 | Same key and same payload repeated sequentially | One logical business effect |
| IDEM-02 | Same key and same payload submitted concurrently | One logical execution; deterministic duplicate response |
| IDEM-03 | Same key reused with a different payload | Rejected or handled exactly as documented; no second effect |
| IDEM-04 | Client times out after server commit, then retries | Original operation is discoverable; no duplicate effect |
| IDEM-05 | Retry after key retention expires | Behavior matches documented expiry policy |
| IDEM-06 | Two tenants use the same key value | Keys remain correctly scoped if tenant-scoped by contract |
| IDEM-07 | Transient dependency failure before commit | Retry follows documented recovery policy |
| IDEM-08 | Permanent validation failure | No unsafe retry loop or partial side effect |

Count durable business effects, not only HTTP requests or response codes. For a payment example, verify the synthetic ledger/processor stub and order state, not merely that the API returned 200.

## 5. Constraints, uniqueness, and data consistency

Test enforcement at the authoritative persistence boundary as well as at the API layer.

- Required values, foreign keys, uniqueness, check constraints, and referential actions.
- Duplicate external identifiers under concurrent creation.
- Numeric precision, rounding, currency scale, and overflow boundaries.
- Null versus absent values where the domain distinguishes them.
- Soft deletion, archival, and uniqueness rules for inactive records.
- Parent/child consistency and cascade behavior.
- Read-after-write expectations and replica lag where replicas are used.
- Outbox/inbox uniqueness and duplicate event delivery handling.

A preflight “does this key exist?” read is not a substitute for a database uniqueness constraint under concurrency. The authoritative constraint and application error mapping must both be tested.

## 6. Asynchronous side effects and the outbox boundary

When a transaction emits an event or queues work, establish the intended relationship between the committed state and message publication.

Test at least:

1. Business transaction rolls back: no event representing a committed change is consumed.
2. Business transaction commits: the expected event becomes available within the documented delivery objective.
3. Publisher retries: duplicate delivery does not duplicate the consumer's business effect.
4. Consumer fails after applying work but before acknowledging: redelivery is safe.
5. Events arrive out of order: version or sequence rules prevent invalid state regression.
6. Poison message: bounded retry, quarantine/dead-letter behavior, and operational visibility match policy.

Do not claim “exactly once” solely because a broker or client offers a delivery feature. Verify the end-to-end business effect and deduplication boundary.

## 7. Fictional worked investigation: last-item oversell

**System:** a fictional inventory service reports one unit available. Two independent order requests attempt to reserve it concurrently.

**Invariant:** at most one reservation may consume the final unit; committed available inventory must never be negative.

**Hypotheses (not findings):**

- H1: the read-check-write sequence is not protected against concurrent reservations.
- H2: a retry repeats a reservation because the operation has no effective idempotency boundary.
- H3: the test fixture or inventory projection is stale, while the authoritative reservation store remains correct.

**Controlled experiment:**

1. Create one synthetic SKU with available quantity one.
2. Create two distinct synthetic orders and principals allowed to reserve it.
3. Synchronize both requests so they contend on the same inventory state.
4. Capture request IDs, idempotency keys (if applicable), timestamps, response outcomes, and correlation IDs.
5. Query the authoritative inventory and reservation records after both operations settle.
6. Repeat with the same logical request/key to isolate duplicate retry behavior.
7. Inspect transaction and service logs for the exact committed/aborted boundary.

**Evidence required to confirm oversell:** two committed reservations consume the same final unit, or the authoritative quantity becomes negative, under a valid controlled fixture. A stale UI count alone is insufficient. If the test is not reproducible, retain the hypothesis as unconfirmed and document the limits of the experiment.

**Candidate regression coverage:** atomic conditional decrement, row/version locking or serializable transaction behavior as appropriate to the design; unique reservation identity; duplicate request handling; rollback after injected failure; and reconciliation of the displayed projection.

## 8. Practical execution checklist

- [ ] Document the invariant and its authoritative data source.
- [ ] Record database engine/version, isolation level, schema, and service build.
- [ ] Use isolated synthetic fixtures with deterministic cleanup.
- [ ] Test success, validation failure, and failure after partial work.
- [ ] Verify rollback across every write inside the transaction boundary.
- [ ] Coordinate real concurrent operations with barriers, not arbitrary sleeps.
- [ ] Cover lost update, duplicate create, oversell, and stale-write risks where relevant.
- [ ] Exercise sequential and concurrent idempotency-key reuse.
- [ ] Simulate timeout after commit and reconcile before retry.
- [ ] Verify constraints at persistence level and API error mapping.
- [ ] Inspect asynchronous delivery, duplicate handling, and ordering rules.
- [ ] Assert durable state and side effects, not only response codes.
- [ ] Keep transient retry handling separate from permanent validation failures.
- [ ] Record hypotheses, observations, confirmed findings, and untested paths separately.
- [ ] Clean up fixtures and capture residual risk.

## 9. Reusable test record

| Field | Value |
|---|---|
| Test ID / invariant | |
| Environment, build, schema revision | |
| Database engine/version and isolation level | |
| Synthetic principal, tenant, and fixture IDs | |
| Operation ID / idempotency key alias (never secret values) | |
| Concurrency coordination method | |
| Failure-injection point | |
| Expected durable state | |
| Expected events/side effects | |
| Actual response and sanitized evidence | |
| Authoritative persisted-state query/result | |
| Retry/duplicate outcome | |
| Finding status: hypothesis / reproduced / confirmed / not reproduced | |
| Cleanup and residual risk | |

## References

- [RFC 9110 — HTTP Semantics, Section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) — idempotent method semantics and retry considerations.
- [PostgreSQL — Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) — PostgreSQL isolation levels and serialization behavior.
- [PostgreSQL — Serialization Failure Handling](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html) — SQLSTATE values and complete-transaction retry guidance.

The service, data, values, and investigation are fictional training material. Database-specific guidance is explicitly labeled; verify behavior against the actual engine and version in use.
