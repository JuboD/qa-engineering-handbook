# Testing principles

**Audience:** engineers choosing coverage under uncertainty.

Testing gives bounded evidence, not a guarantee of correctness. The following applications are original examples informed by established testing principles.

| Idea | Engineering implication | Example |
| --- | --- | --- |
| Evidence has limits | Report the scope and conditions of each result | A login smoke test does not establish account recovery coverage |
| Search space grows rapidly | Select meaningful combinations based on risk | Choose device, permission, and network configurations |
| Earlier feedback reduces avoidable rework | Evaluate requirements before implementation | Challenge missing conflict-handling rules |
| Failures may concentrate | Use relevant defect history without excluding other areas | Prioritize a frequently changed session component |
| Repetition has diminishing discovery value | Keep useful regression checks and evolve exploration | Add concurrent refresh and expiry conditions |
| Context determines the approach | Match depth to consequences and architecture | A checkout journey differs from a cosmetic setting |
| Correct implementation is insufficient | Evaluate whether intended outcomes meet user needs | A technically valid form may have an unsuitable business workflow |

## Fictional scenario: coverage limits in a feed

A feed supports refresh, pagination, external navigation, and background recovery. Assume existing UI checks all begin with a fresh session and stable connectivity.

| Dimension | Representative conditions |
| --- | --- |
| Lifecycle | Cold launch, foreground, resumed |
| Network | Stable, interrupted, recovered |
| Data | Empty, partial page, multiple pages |
| Navigation | Internal, external, repeated external |
| Activity | Idle, refresh pending, pagination pending |

The simple Cartesian product contains 243 combinations. Actual feasible transitions and timing constraints make the system more complex. Running every combination mechanically is not necessarily the best strategy.

Define a testable invariant: if the product requires unique feed items, each content identity should occur at most once. Select combinations likely to break that invariant, such as repeated external navigation during pagination. Compare identifiers, callback invocations, request ordering, and rendered state. Use regression checks for deterministic invariants and exploratory sessions for unexpected sequences.

A duplicate item is evidence of failure. Repeated callbacks or incorrect merging are only possible explanations until tested.

## Evaluating evidence

An informative result identifies test basis, environment, inputs, actions, expected outcome, observation, and limitations. Replace sweeping claims about stability with a bounded statement about tested conditions and remaining gaps.

A failed check may reflect a product defect, incorrect assertion, invalid data, or unavailable dependency. A passing check may miss side effects.

## Practical checklist

- [ ] Coverage targets plausible failure modes and consequences.
- [ ] Regression and exploration complement one another.
- [ ] Defect history informs rather than determines all coverage.
- [ ] Assertions have meaningful oracles and relevant configurations.
- [ ] Results state limitations and separate observation from hypothesis.
- [ ] Validation evaluates the intended user outcome.

## References

- [ISTQB CTFL v4.0](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/) — established testing principles. The scenario and its coverage matrix are original.
