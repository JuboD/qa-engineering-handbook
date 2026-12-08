# Test oracles and invariants

**Audience:** QA engineers creating meaningful assertions, including automated checks.

A test oracle is a basis for determining whether observed behavior is acceptable. A test can execute successfully yet provide little useful evidence if its oracle is weak or incorrect. An invariant is a property that must hold across the conditions defined by a model or contract.

## Select an oracle

| Oracle basis | Example | Limitation |
| --- | --- | --- |
| Agreed requirement | A deleted item is absent after a successful refresh | Requirement may omit conflicts or delays |
| Protocol or service contract | A response conforms to the documented schema | Schema validity does not establish correct business data |
| Authoritative state | Compare item IDs to an authorized service read | Read consistency may be delayed |
| Independent model | Calculate expected totals from known synthetic inputs | Model may repeat implementation assumptions |
| Invariant | Total quantity is conserved during a transfer | Scope and permitted changes must be defined |
| Metamorphic relation | Reordering input leaves an order-independent result unchanged | Relation must be justified by the contract |

Avoid treating the system's own response as both actual and expected without an independent basis. A previous release can be useful for comparison but may contain the same defect.

## Fictional example: inventory transfer

Assume a closed system transfers items between two inventories without creating, destroying, or consuming units. There are no concurrent operations other than the one being evaluated, and the result is assessed after its specified consistency point.

Before a transfer, inventory A contains 8 units and B contains 2. A transfer of 3 from A to B should produce A=5 and B=5.

| Assertion | Expected |
| --- | --- |
| Source balance | 5 |
| Destination balance | 5 |
| Conservation | A + B remains 10 |
| Nonnegative balances | Both balances remain at least zero |
| Operation identity | One logical accepted transfer |

Conservation alone is insufficient: an implementation that does nothing would also preserve the total. Combine independent exact outcomes with invariants and operation records.

For a rejected transfer, verify the balances remain at their baseline after the operation has settled. For a retry, derive the expected effect from the actual idempotency contract; not every repeated request represents the same logical operation.

## Metamorphic testing

When an exact result is difficult to predict, a justified relationship between multiple executions can expose errors. For example, an order-independent sum of integer item quantities should be unchanged when the same input rows are reordered, provided all other conditions and the input multiset remain the same.

Do not apply that relationship to an order-sensitive calculation or a paginated response whose sorting semantics depend on input ordering.

## Investigation and automation

If an invariant fails, retain the initial state, input, operation identifiers, intermediate observations, and final state. Determine whether the failure reflects a real product defect, a weak oracle, an inconsistent snapshot, or an unmodeled concurrent action. A transient discrepancy in an eventually consistent system is not automatically a violation; evaluate the specified consistency guarantees and time limits.

Prefer assertions that report the expected property, actual values, and diagnostic context. Use independently prepared fixtures and reset the environment between tests where isolation is required.

## Checklist

- [ ] The oracle comes from an appropriate, explicit test basis.
- [ ] Assertions distinguish business outcomes from transport or UI success.
- [ ] Invariants identify scope, permitted changes, and evaluation timing.
- [ ] Exact outcomes complement broad properties where feasible.
- [ ] An inconclusive observation is not misreported as a pass.
- [ ] Expected values are not copied from the system under test without independent validation.

## Related topics

- [State transition testing](state-transition-testing.md)
- [Negative testing and edge cases](negative-testing-and-edge-cases.md)

## References

- [ISTQB glossary](https://glossary.istqb.org/) — test oracle terminology.
- [NIST SP 800-142, Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final) — formal models for expected results.
