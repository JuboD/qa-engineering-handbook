# Quality ownership and culture

**Audience:** QA engineers, developers, product owners, and engineering managers.

Quality is a shared outcome, but shared ownership should not mean ambiguous accountability. Different contributors identify risks, design controls, gather evidence, and make decisions according to the organization's governance.

## Example responsibility model

This is a recommended starting point, not a universal assignment.

| Activity | Contributors | Accountable role |
| --- | --- | --- |
| Define intended behavior | Product, design, engineering, QA | Designated product owner |
| Implement technical controls | Engineering, security, operations | Technical owner |
| Plan and execute risk-based evaluation | QA, developers, specialists | Test activity owner |
| Investigate and fix defects | QA, developers, service owners | Relevant technical owner |
| Assess release risk | QA, product, engineering, operations | Designated release authority |
| Improve processes | Cross-functional team | Assigned improvement owners |

Independent evaluation can reveal assumptions authors overlook. For high-risk work, formal independence or segregation of duties may be necessary. Establish governance rather than assuming it from job titles.

## Fictional scenario: intermittent loading failure

A feature sometimes leaves its loading indicator visible after returning from background. QA has reproduced the issue under some configurations, but no cause is confirmed.

A useful release discussion includes affected journeys, observed frequency under stated conditions, impact, workaround, missing evidence, proposed mitigations, and the decision owner.

QA should report uncertainty without relabeling inconclusive results as passing. Developers can investigate lifecycle events and overlapping requests. The designated release authority assesses residual risk according to the organization's policy.

If delivery proceeds, document the rationale, accountable decision-maker, monitoring expectations, and mitigation or rollback triggers. This is a decision under uncertainty, not proof that the defect is harmless.

## Behaviors that support quality

- Review requirements and failure handling early.
- Make test evidence and unresolved risks discoverable.
- Discuss mechanisms and contributing factors rather than personal blame.
- Invest in testability, observability, maintenance, and technical debt.
- Assign concrete retrospective actions and evaluate their effects.

Avoid rewarding defect counts or test-case volume in isolation. Combine appropriate measures of risk coverage, unresolved impact, feedback latency, and limitations. Define denominators and context before comparing periods or teams.

## Practical checklist

- [ ] Quality responsibilities and release authority are explicit.
- [ ] Independent assessment is used where appropriate.
- [ ] Evidence and uncertainty can be reported without pressure.
- [ ] Risk acceptance identifies an accountable decision-maker.
- [ ] Incidents and recurring failures inform prevention.
- [ ] Metrics support useful behavior rather than arbitrary volume.

## Related topics

- [Risk-based testing](risk-based-testing.md)
- [Risk assessment worksheet](risk-assessment-worksheet.md)

## References

- [ISTQB CTFL v4.0](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/) — whole-team approach, testing independence, and feedback.
