# Chapter II — Test design techniques

Test design turns product behavior and risk into observable test conditions, representative data, and meaningful assertions. This chapter develops systematic coverage before complementing it with experience-based exploration.

## Published guides

| Guide | Coverage objective | Worked example |
| --- | --- | --- |
| [Equivalence partitioning](equivalence-partitioning.md) | Representative input classes | API pagination parameter |
| [Boundary value analysis](boundary-value-analysis.md) | Values surrounding thresholds | Game inventory quantity |
| [Decision tables](decision-tables.md) | Business-rule combinations | Media playback entitlement |
| [State transition testing](state-transition-testing.md) | States, events, and transitions | Asynchronous mobile save |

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

Combine techniques where appropriate. For example, derive quantity boundaries first, then evaluate whether a promotion applies at those quantities under different membership conditions.

## Planned follow-up

Pairwise testing, exploratory testing, error guessing, negative testing, edge-case identification, and test oracles and invariants are planned. The four published guides are an initial collection, not the completed chapter.

Read [risk-based testing](../01-quality-engineering-foundations/risk-based-testing.md) to prioritize coverage and return to the [handbook index](../README.md).

## References

- [ISTQB CTFL syllabus v4.0.1, chapter 4](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=38) — source for the established technique categories. The syllabus is owned by ISTQB and its authors; the handbook scenarios are original.
