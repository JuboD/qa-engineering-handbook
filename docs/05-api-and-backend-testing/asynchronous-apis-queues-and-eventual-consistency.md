# Asynchronous APIs, Queues, and Eventual-Consistency Testing

## Purpose

Asynchronous workflows separate request acceptance from completion. A successful HTTP response may mean that work was accepted or durably queued; it does not necessarily prove that downstream state has changed. QA must verify the contract at each observable boundary: submission, publication, consumption, side effect, and externally visible completion.

This guide uses a fictional order-fulfilment service. All identifiers, payloads, timings, and outcomes are illustrative. Replace timing thresholds with explicit service-level objectives (SLOs) and documented product contracts; do not infer guarantees from a broker's defaults.

## 1. Model the workflow before writing tests

Draw the lifecycle and identify the authoritative state at each boundary.

```text
Client -> API -> durable command/outbox -> broker -> consumer
                                             |
                                             v
                                      business database
                                             |
                                             v
                                      downstream event
                                             |
                                             v
                                      status/query API
```

For each transition, record:

| Boundary | Observable evidence | Typical failure |
| --- | --- | --- |
| Request accepted | response, operation ID, persisted command | request acknowledged but command lost |
| Event published | broker record/trace or outbox state | duplicate, missing, malformed event |
| Event consumed | consumer acknowledgement and processing record | redelivery, poison message, stuck offset |
| Side effect applied | authoritative database or downstream state | duplicate charge, partial update |
| Completion exposed | status resource or callback | stale status, missing notification |

A correlation identifier links related work across components. An idempotency key, when supported, serves a different purpose: it lets the system recognize repeated submissions of the same logical operation. Do not treat correlation IDs as deduplication keys.

## 2. Define delivery and processing semantics precisely

Distinguish these concepts in the test oracle:

- **At-most-once delivery:** a message is not redelivered, but loss may be possible.
- **At-least-once delivery:** a message is retried until acknowledged under the system's assumptions; duplicate delivery is possible.
- **Effectively-once business outcome:** duplicate deliveries may occur, but application-level deduplication or transactional processing prevents duplicate business effects within a defined scope.
- **Ordering:** define whether order is guaranteed globally, per key, per partition, per aggregate, or not at all.

Avoid an unqualified “exactly once” assertion. Guarantees are bounded by the broker, producer, consumer, transaction boundary, external side effects, and failure model. A broker's transaction feature does not automatically make a separate payment provider or database side effect exactly once.

## 3. Build a contract-driven test matrix

Start with the API and event contract. Record required headers, schema version, event identity, correlation, partition/routing key, acknowledgement policy, retry policy, retention, ordering scope, and terminal failure behavior.

| Scenario | Stimulus | Expected oracle |
| --- | --- | --- |
| Valid submission | Submit a valid command | Contract-defined accepted response and stable operation reference |
| Duplicate submission | Repeat same logical request with same idempotency key | One logical operation; response behavior matches contract |
| Distinct submission | Submit same payload with a new key | Separate operation if the contract defines keys as operation identity |
| Duplicate event | Deliver same event identity twice | No duplicate business side effect when deduplication is promised |
| Delayed consumer | Pause consumer after acceptance | Operation remains pending; eventual completion within the agreed SLO |
| Consumer restart | Stop consumer before/after processing boundary | Recovery without loss or duplicate effect beyond documented semantics |
| Out-of-order events | Deliver version N+1 before N | Reject, buffer, reconcile, or apply according to versioning contract |
| Poison message | Deliver schema-invalid or permanently invalid event | Bounded retry and observable dead-letter/quarantine behavior |
| Downstream outage | Make dependency unavailable | Retry/backoff or terminal failure behavior is observable and bounded |
| Replay | Reprocess retained event or redrive dead letter | Replay policy prevents unintended duplicate external effects |
| Expired message | Process after configured retention/expiry boundary | Contract-defined expiry or rejection behavior |
| Status polling | Poll before, during, and after processing | Monotonic or otherwise specified state transitions; no false completion |

## 4. Verify eventual consistency with bounded assertions

Eventual consistency means replicas or derived views may temporarily disagree and converge later. It does not mean “wait an arbitrary amount of time and hope.”

Define:

1. **Source of truth:** which store or service owns the business fact?
2. **Projection:** which read model, cache, search index, or downstream service may lag?
3. **Consistency window:** what maximum delay is promised under normal conditions?
4. **Completion signal:** what observable event indicates the projection is ready?
5. **Failure policy:** what happens if convergence does not occur within the bound?

Use polling with a deadline rather than a fixed sleep:

```pseudo
deadline = monotonic_now() + documented_timeout
last_observation = none

while monotonic_now() < deadline:
    observation = read_projection(operation_id)
    record(observation)

    if observation satisfies expected_invariant:
        PASS

    last_observation = observation
    wait_with_bounded_backoff()

FAIL with timeout, last_observation, correlation_id, and timeline
```

Use a monotonic clock for elapsed-time measurement. Capture wall-clock timestamps separately for cross-system log correlation, and account for clock skew. Do not assert a specific internal propagation order unless it is part of the public contract.

A timeout is evidence that the stated condition was not observed within the configured bound. It does not, by itself, identify the component that caused the delay.

## 5. Exercise retries, acknowledgement, and crash windows

The most valuable tests interrupt processing around durable boundaries. Coordinate fault injection with the environment owner; use isolated test topics, synthetic accounts, and reversible fixtures.

| Interruption point | Question to answer |
| --- | --- |
| Before publish | Can the accepted command be recovered or safely rejected? |
| After publish, before producer receives confirmation | Can producer retry create a duplicate? |
| After consumer receives message, before side effect | Will message be redelivered after restart? |
| After side effect, before acknowledgement | Can redelivery repeat the side effect? |
| After acknowledgement, before downstream commit | Can the system acknowledge work that was not durably applied? |
| During retry backoff | Are attempts bounded and delays consistent with policy? |
| During dead-letter routing | Is the original payload and failure context preserved securely? |

For each injected failure, verify both the event lifecycle and the business invariant. “Message exists in the broker” is not proof that the business operation completed.

## 6. Test dead-letter and replay paths

A dead-letter queue (DLQ) or quarantine stream should make terminal processing failures observable and recoverable without creating an uncontrolled retry loop.

Check:

- The retry limit and terminal routing rule are explicit.
- The original event identity, schema/version, correlation data, and failure reason remain available.
- Sensitive payload fields are masked or access-controlled in logs and DLQ tooling.
- Operators can distinguish transient infrastructure failures from deterministic validation failures.
- Redrive requires appropriate authorization and records who initiated it.
- Redrive preserves the original event identity or uses a documented replay identity.
- Reprocessing is safe for already-applied side effects.
- Retention and deletion policies are defined.

Do not publish secrets or personal data into test fixtures, screenshots, or example logs.

## 7. Validate ordering and version handling

Ordering guarantees are often narrower than teams assume. Verify the documented scope, such as per aggregate key or partition.

Fictional example: an order emits `OrderCreated(version=1)`, then `OrderPaid(version=2)`. The consumer receives version 2 first.

Possible valid designs include buffering until version 1 arrives, rejecting and retrying, or rebuilding state from an authoritative source. The test must assert the chosen contract, not prescribe one implementation universally.

Include duplicate version, missing version, stale version, conflicting same-version payload, and replay cases. If events carry sequence numbers, assert monotonicity within the declared ordering key.

## 8. Observability and evidence

Capture a minimal evidence bundle for each run:

- Operation ID, event ID, correlation ID, and idempotency key (redacted or synthetic).
- Request/response and event schema version.
- Producer acknowledgement and consumer processing outcome.
- Relevant trace/span identifiers and component names.
- Source-of-truth state and read-model observations.
- Attempt count, retry delay, terminal route, and redrive action.
- Timestamp source, timezone, and known clock-skew limitations.
- Environment/build/configuration identifiers.

AsyncAPI defines message and correlation metadata for describing event-driven APIs. OpenTelemetry provides trace context conventions; propagate context intentionally across message boundaries rather than assuming HTTP headers automatically survive queue publication.

## 9. Fictional investigation: accepted order never becomes visible

**Symptom:** The order API returns an accepted response and operation ID. The status endpoint remains pending beyond the fictional 30-second test SLO.

**Initial hypotheses (not findings):**

1. The producer did not publish the event.
2. The consumer is paused or lagging.
3. The consumer rejected the payload due to schema incompatibility.
4. The business transaction rolled back after processing.
5. The write succeeded but the read projection did not converge.
6. The status API is reading a stale cache.

**Controlled investigation:**

1. Query the authoritative operation record using the operation ID.
2. Locate the outbox/publication evidence and match event identity.
3. Inspect consumer receipt, attempt count, and terminal routing.
4. Verify the business database transaction and relevant invariant.
5. Compare the authoritative record with the read projection.
6. Inspect cache age/invalidation evidence if only the status endpoint is stale.
7. Repeat with a synthetic operation and capture a complete trace.

**Finding format:** State only what the evidence proves. Example: “The event was published and consumed; the consumer recorded a schema-validation rejection for version X. The business side effect was not applied.” Do not claim the schema mismatch is the root cause until the contract and deployed producer/consumer versions have been compared.

## 10. Reusable test record

```text
Scenario:
Contract / SLO reference:
Environment and build:
Operation ID:
Event ID:
Correlation ID:
Idempotency key (synthetic/redacted):
Expected delivery and ordering semantics:
Fault or stimulus:
Observed timeline:
Authoritative state:
Projection/read-model state:
Retries / acknowledgements / DLQ outcome:
Expected invariant:
Actual result:
Evidence links:
Hypotheses:
Confirmed findings:
Limitations / clock-skew notes:
Cleanup performed:
```

## 11. Review checklist

- [ ] Acceptance is distinguished from completion.
- [ ] Delivery, ordering, and processing guarantees are explicit and scoped.
- [ ] Duplicate delivery and duplicate submission are tested separately.
- [ ] Correlation identifiers and deduplication keys are not conflated.
- [ ] Event schema/version compatibility is covered.
- [ ] Consumer crash windows and acknowledgement boundaries are exercised.
- [ ] Eventual-consistency assertions use a documented deadline and invariant.
- [ ] Retry, backoff, poison-message, DLQ, and replay behavior are observable.
- [ ] External side effects are checked independently of broker state.
- [ ] Evidence includes identifiers, timeline, attempts, and authoritative state.
- [ ] Tests use synthetic data and isolated infrastructure.
- [ ] Cleanup and replay safety are verified.

## References

- [AsyncAPI Specification 3.1.0](https://www.asyncapi.com/docs/reference/specification/v3.1.0) — message contracts, channels, operations, and correlation identifiers.
- [Apache Kafka Design: Message Delivery Semantics](https://kafka.apache.org/44/design/design/) — at-most-once, at-least-once, and exactly-once semantics and their boundaries.
- [Apache Kafka Documentation](https://kafka.apache.org/documentation/) — producer/consumer concepts, topics, partitions, and event processing.
- [OpenTelemetry Context Propagation](https://opentelemetry.io/docs/concepts/context-propagation/) — propagating trace context across service boundaries.

Broker-specific behavior is implementation-dependent. Verify the deployed broker version, client configuration, transaction scope, and external side-effect boundaries before translating these examples into release criteria.
