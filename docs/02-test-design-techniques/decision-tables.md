# Decision table testing

**Audience:** QA engineers validating business rules. **Prerequisites:** a defined test basis and representative data.

Decision tables connect combinations of conditions to expected actions. They expose conflicts, missing rules, and incorrect precedence before the implementation is tested.

## Fictional example: media playback entitlement

Assume a signed-in media application evaluates three independent conditions: subscription active (S), region permitted (R), and content available (A). The agreed rule order is: unavailable content takes precedence, then regional restriction, then inactive subscription. Playback is permitted only when all conditions are true.

All eight combinations are feasible in this fictional model. Real entitlement systems may deliberately return a different error precedence to avoid disclosing restricted information; use the actual approved policy.

## Full decision table

Each rule is shown as a row for readability.

| Rule | S | R | A | Expected decision | Playback started |
| --- | --- | --- | --- | --- | --- |
| DT-01 | T | T | T | Allow | Yes |
| DT-02 | T | T | F | Content unavailable | No |
| DT-03 | T | F | T | Region restricted | No |
| DT-04 | T | F | F | Content unavailable | No |
| DT-05 | F | T | T | Subscription required | No |
| DT-06 | F | T | F | Content unavailable | No |
| DT-07 | F | F | T | Region restricted | No |
| DT-08 | F | F | F | Content unavailable | No |

T means true and F means false.

Verify the user-facing outcome, authoritative access decision, and whether playback resources are authorized. A blocked button alone does not demonstrate that the service enforces entitlement.

## Reduced representation

A dash means the condition does not alter the expected decision in that rule.

| Rule | S | R | A | Decision |
| --- | --- | --- | --- | --- |
| R1 | - | - | F | Content unavailable |
| R2 | - | F | T | Region restricted |
| R3 | F | T | T | Subscription required |
| R4 | T | T | T | Allow |

The reduced model preserves the specified decisions, but executing one case per reduced rule can miss incorrect interactions hidden by the dash. Use the full table when precedence is important and the model is small. If reducing a larger table, record the justification and the omitted combinations. Impossible combinations need documented constraints; they are not interchangeable with irrelevant conditions.

## Coverage and diagnostic strategy

Seven exercised rules out of eight feasible full-table rules equals 87.5% full-table coverage. If a reduced model is used, explicitly report its separate denominator rather than implying all eight combinations were tested.

When a rule fails, isolate one condition at a time using controlled fixtures. Compare entitlement inputs, authoritative service response, cached client state, and user-visible result. A stale subscription, region mismatch, or incorrect rule precedence is a hypothesis until evidence supports it.

## Regression and edge conditions

Evaluate subscription expiry while playback is pending, regional changes between authorization and playback, stale entitlement caches, and unavailable dependencies. These involve state, timing, or unknown conditions outside the simple Boolean model. Define expected behavior separately before testing.

## Checklist

- [ ] Conditions and actions trace to agreed requirements.
- [ ] Conflicts and precedence are explicit.
- [ ] Feasible combinations have unambiguous outcomes.
- [ ] Reductions and excluded combinations are justified.
- [ ] Assertions inspect authoritative access and visible behavior.
- [ ] Coverage reports identify the exact table and denominator.

## Related topics

- [State transition testing](state-transition-testing.md)
- [Equivalence partitioning](equivalence-partitioning.md)

## References

- [ISTQB CTFL syllabus v4.0.1, section 4.2.3](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=41) — decision tables and coverage. The entitlement rules are original.
