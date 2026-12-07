# Quality assurance, quality control, and quality engineering

**Audience:** QA engineers and developers. **Prerequisites:** familiarity with software delivery.

QA, QC, testing, and quality engineering describe complementary concerns. Job titles do not necessarily reflect the distinction.

## Working definitions

| Concept | Primary concern | Example |
| --- | --- | --- |
| Quality assurance (QA) | Confidence in processes used to achieve quality | Review requirements to prevent ambiguous acceptance criteria |
| Quality control (QC) | Evaluate a work product against quality requirements | Inspect a release candidate against acceptance criteria |
| Software testing | Evaluate work products, discover defects, and gather evidence | Exercise session expiration against its expected contract |
| Quality engineering (QE) | Incorporate quality considerations and feedback into engineering practices | Establish invariants, contract tests, telemetry, and recovery controls |

QE is used here as a broad engineering discipline rather than a standardized role. Testing includes static activities such as specification reviews and dynamic activities involving execution.

Verification evaluates whether specified requirements are fulfilled; validation evaluates whether the product meets its intended use. Implementing an unsuitable requirement correctly does not eliminate product risk.

## Fictional scenario: interrupted save

A reading application lets users save articles. The service accepts a request, but connectivity is lost before the client receives confirmation.

- QA: improve requirements review so ambiguous recovery behavior is identified before implementation.
- QC and testing: reproduce the interruption and inspect the resulting UI and persisted records.
- QE: establish a stable logical operation identity, retry semantics, observability, and regression checks.
- Validation: evaluate whether users understand pending and recovery states.

A duplicate item rendered on screen is an observed symptom, not proof of duplicate database records. Compare client state and service responses with authorized access to persistent state. Potential causes include repeated state insertion, duplicate responses, or incorrect retry handling; each remains a hypothesis until supported by evidence.

## Investigation workflow

1. Establish intended behavior, including missing or ambiguous requirements.
2. Identify the work product, process, or control requiring evaluation.
3. Capture build, environment, inputs, expected outcome, and observed outcome.
4. Test competing hypotheses using controlled experiments.
5. Verify corrective actions and identify remaining risk.

## Practical checklist

- [ ] Distinguish process deficiencies from observed product failures.
- [ ] Establish requirements and intended user outcomes.
- [ ] Collect evidence that can distinguish visible symptoms from underlying state.
- [ ] Identify owners for corrective and preventive actions.
- [ ] Record limitations and residual risks.

## Related topics

- [Risk-based testing](risk-based-testing.md)
- [Risk assessment worksheet](risk-assessment-worksheet.md)

## References

- [ISTQB Certified Tester Foundation Level](https://www.istqb.org/certifications/certified-tester-foundation-level/) — terminology and foundations of testing.
