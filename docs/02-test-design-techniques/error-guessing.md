# Error guessing

**Audience:** QA engineers applying technical knowledge and defect history to test design.

Error guessing uses knowledge of recurring failure patterns, system behavior, and prior defects to identify conditions likely to reveal problems. The technique produces test ideas and hypotheses; it does not establish that a particular defect exists.

## Failure-pattern catalog

| Pattern | Test idea | Evidence to inspect |
| --- | --- | --- |
| Off-by-one comparison | Evaluate exact limits and adjacent values | Input, validation decision, state effects |
| Stale response | Deliver earlier request after a newer request | Operation IDs, response order, visible state |
| Duplicate event | Repeat a callback or navigation action | Event count, unique identifiers, state |
| Missing cleanup | Enter and leave a feature repeatedly | Subscription counts, resource and lifecycle events |
| Partial write | Interrupt confirmation after a controlled submission | Authoritative persistence, response, retry state |
| Missing authorization | Submit an operation using a synthetic unauthorized account | Access decision, response content, side effects |
| Invalid cache key | Change account or filter while cached data exists | Cache scope, returned IDs, client state |

Use only authorized environments and synthetic accounts. A failure pattern is a starting point, not permission to test unrelated or production systems.

## Fictional example: repeated deep links

A mobile app accepts links that open a content detail and optionally update a feed. Assume the product contract permits one visible feed item per content identity.

| Test ID | Test idea | Expected evidence |
| --- | --- | --- |
| EG-01 | Open the same valid link twice from foreground | One feed item for that identity |
| EG-02 | Open the same link again before the first request completes | No duplicate item or contradictory pending state |
| EG-03 | Open a different link while the first is pending | Correct destination and contract-defined feed state |
| EG-04 | Background and resume during external navigation | Consistent navigation and feed identity |
| EG-05 | Open a link to deleted or inaccessible content | Safe error or fallback with no unauthorized content |

Possible mechanisms include duplicate navigation callbacks, repeated insertion, incorrect merge behavior, or duplicate data from the service. To distinguish them, record content IDs and callback counts, inspect authorized API responses, and compare the client state immediately before and after insertion. Reproduce the smallest sequence that violates the uniqueness rule.

A developer's explanation can guide investigation but is not independent evidence by itself. Confirm a causal claim through controlled reproduction, code-level evidence, or another appropriate mechanism.

## Keep the technique disciplined

Maintain a short, periodically reviewed catalog based on defects and architecture. Remove obsolete patterns, add newly observed risks, and record the applicable context. Use [boundary value analysis](boundary-value-analysis.md) and [decision tables](decision-tables.md) where formal coverage is useful. Error guessing complements rather than replaces them.

## Checklist

- [ ] Test ideas have a reason grounded in architecture, risk, or prior evidence.
- [ ] Expected behavior comes from the actual contract or a labeled assumption.
- [ ] Potential mechanisms are not reported as confirmed defects.
- [ ] Findings include reproducible conditions and supporting evidence.
- [ ] Confirmed failures inform prevention and regression coverage.

## References

- [ASTQB, CTFL section 4.4, experience-based techniques](https://astqb.org/4-4-experience-based-test-techniques/) — error guessing and related techniques.
