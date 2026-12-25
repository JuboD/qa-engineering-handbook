# Chapter V — API and backend testing

API testing verifies observable service contracts, security boundaries, state transitions, and data integrity independently of a particular user interface.

## Published guides

- [API contract testing and schema validation](api-contract-testing-and-schema-validation.md) — OpenAPI and JSON Schema coverage, HTTP semantics, authorization, negative cases, and compatibility review.
- [Authentication, authorization, and tenant-isolation testing](authentication-authorization-and-tenant-isolation.md) — principal/action/resource matrices, credential lifecycle, object-level access, and cross-tenant data boundaries.
- [Data integrity, transaction, concurrency, and idempotency testing](data-integrity-transactions-concurrency-and-idempotency.md) — invariants, atomicity, concurrent anomalies, retry safety, persistence constraints, and asynchronous side effects.

## Planned coverage

- Asynchronous APIs, queues, event delivery, and eventual consistency.
- Pagination, filtering, sorting, and query semantics.
- Service virtualization, dependency failures, and backend test environments.
- Contract evolution and consumer-driven compatibility.
- Review Chapter V coverage and compatibility guidance.

## Learning outcomes

- Derive API tests from a versioned contract and operation semantics.
- Distinguish schema conformance from business-rule correctness.
- Test authentication separately from authorization and tenant isolation.
- Design safe tests for retries, concurrency, and persistent state.
- Assess contract changes from the perspective of API consumers.

Return to the [handbook index](../README.md).
