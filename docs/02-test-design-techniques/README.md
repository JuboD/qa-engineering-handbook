# Chapter II — Test design techniques

Test design turns product behavior and risk into observable test conditions, representative data, and meaningful assertions. This chapter develops systematic coverage before complementing it with experience-based exploration.

## Published guides

| Guide | Coverage objective | Worked example |
| --- | --- | --- |
| [Equivalence partitioning](equivalence-partitioning.md) | Representative input classes | API pagination parameter |
| [Boundary value analysis](boundary-value-analysis.md) | Values surrounding thresholds | Game inventory quantity |
| [Decision tables](decision-tables.md) | Business-rule combinations | Media playback entitlement |
| [State transition testing](state-transition-testing.md) | States, events, and transitions | Asynchronous mobile save |
| [Pairwise testing](pairwise-testing.md) | Feasible two-way parameter interactions | Mobile notification preferences |
| [Exploratory testing](exploratory-testing.md) | Adaptive risk investigation | Stale state after tab switching |
| [Error guessing](error-guessing.md) | Failure-pattern-driven test ideas | Repeated deep links |
| [Negative testing and edge cases](negative-testing-and-edge-cases.md) | Safe handling of unexpected conditions | Profile image upload |
| [Test oracles and invariants](test-oracles-and-invariants.md) | Meaningful outcome assertions | Inventory conservation |

## Learning outcomes

- Model a testable domain and identify coverage items.
- Select test values with a documented rationale instead of arbitrary repetition.
- Identify missing or contradictory rules before execution.
- Derive sequences that challenge asynchronous and stateful behavior.
- Report model coverage and its limitations without confusing it with product correctness.

## Choosing a technique

| Risk or question | Starting technique |
| --- | --- |
| Which categories are processed differently? | Equivalence partitioning |
| Where does behavior change on an ordered scale? | Boundary value analysis |
| Which combinations of conditions change the decision? | Decision table testing |
| Does prior state or event order affect the outcome? | State transition testing |
| Which configuration interactions need coverage? | Pairwise testing |
| What uncertainty needs investigation during execution? | Exploratory testing and error guessing |
| What should happen when prerequisites fail? | Negative testing |
| What evidence establishes acceptable behavior? | Test oracles and invariants |

Combine techniques where appropriate. For example, derive quantity boundaries first, then evaluate whether a promotion applies at those quantities under different membership conditions.

## Review status

All originally planned Chapter II topics now have an initial guide. Technical and maintainer review remain pending. Combine the techniques in realistic scenarios rather than treating them as interchangeable coverage metrics.

Read [risk-based testing](../01-quality-engineering-foundations/risk-based-testing.md) to prioritize coverage and return to the [handbook index](../README.md).

## References

- [ISTQB CTFL syllabus v4.0.1, chapter 4](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=38) — source for the established technique categories. The syllabus is owned by ISTQB and its authors; the handbook scenarios are original.
