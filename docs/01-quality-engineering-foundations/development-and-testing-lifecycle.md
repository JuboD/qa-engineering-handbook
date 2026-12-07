# Development and testing lifecycle

**Audience:** engineers planning quality activities across a change. **Prerequisites:** basic requirements and software delivery knowledge.

The software development lifecycle (SDLC) describes how a product evolves from discovery through operation. The software testing lifecycle (STLC) organizes the testing work within that evolution. Neither requires a single universal sequence of handoffs. In iterative delivery, design, execution, analysis, and feedback overlap.

## Quality activities across delivery

| Concern | QA and engineering activities | Useful evidence |
| --- | --- | --- |
| Discovery | Identify user needs, risks, ambiguities | Risk statements and acceptance criteria |
| Design | Review contracts, states, failure handling | State models and reviewed interfaces |
| Implementation | Evaluate components and integrations | Automated results and defect evidence |
| Integration | Exercise representative journeys and dependencies | Traceable results and environment details |
| Release | Assess regression, readiness, and residual risk | Release assessment and rollback criteria |
| Operation | Observe behavior and investigate incidents | Authorized telemetry and incident findings |

Testing in production requires explicit authorization and safeguards. An environment should be representative for the risk being assessed; exact replication is not always necessary or feasible.

## Testing as a feedback loop

```mermaid
flowchart TD
    A[Understand objectives and risks] --> B[Identify test conditions]
    B --> C[Design tests and prepare data]
    C --> D[Execute or review]
    D --> E[Evaluate evidence]
    E --> F[Report coverage and residual risk]
    E --> B
    F --> A
```

Planning and monitoring continue throughout. Design establishes how to recognize acceptable behavior. Implementation prepares checks, data, and environments. Completion consolidates evidence and lessons. Findings can trigger replanning.

## Fictional scenario: notification preferences

An account-level notification preference should synchronize across web and mobile.

| Stage | Example contribution |
| --- | --- |
| Requirements | Define behavior for concurrent changes and failed saves |
| Design | Establish authority, conflict handling, and pending state |
| Implementation | Exercise persistence and service contract checks |
| Integration | Test both clients, offline transitions, delayed responses, and sign-out |
| Release | Assess migration, monitoring, and recovery |
| Operation | Observe authorized synchronization indicators and investigate anomalies |

A correct UI is not sufficient evidence of synchronization. Compare the service state and both clients against the defined conflict policy. Caching, deferred writes, response ordering, and persistence faults are possible explanations for stale values, not confirmed causes.

## Early and operational feedback

Shift-left emphasizes early feedback such as contract reviews and component testing. Operational feedback, sometimes called shift-right, evaluates behavior closer to or within production under appropriate controls. A mock may expose predictable authorization failure paths early, whereas integration testing can uncover configuration problems that the mock cannot represent.

## Practical checklist

- [ ] Test objectives reflect changed behavior and user risk.
- [ ] Ambiguous requirements are raised early.
- [ ] Data, environments, dependencies, and assumptions are recorded.
- [ ] Cross-system and negative conditions are evaluated where justified.
- [ ] Release evidence identifies blocked, skipped, and inconclusive checks.
- [ ] Recovery and monitoring have designated owners.
- [ ] Findings inform future coverage.

## References

- [ISTQB CTFL v4.0](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/) — test activities and lifecycle context.
- [NIST SSDF v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) — secure practices integrated into delivery.
