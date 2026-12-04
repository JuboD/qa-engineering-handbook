# Risk-based testing

Risk-based testing uses potential product harm and uncertainty to decide what to test, how deeply, and in what order. It is a continuing decision process: a new defect, design change, or failed assumption can change the priorities. Testing supplies evidence for decisions; passing tests do not prove that a risk has disappeared.

**Audience:** QA engineers planning a release or investigating a change. **Prerequisites:** a basic understanding of the product, intended users, system boundaries, and the release scope.

## Separate product risk from project risk

A **product risk** concerns harm caused by product behavior: for example, a user is charged twice after retrying a payment. A **project risk** threatens delivery, such as a test environment being unavailable. Project risks can reduce the evidence available about product risks, but should be tracked separately so a schedule problem is not mistaken for a product failure.

## Build a useful risk statement

Describe the condition, failure, and consequence: **When [condition], [failure] may occur, causing [harm]**. Add an owner, affected users, assumptions, evidence, and a review date. A vague item such as “payments are risky” does not identify a testable failure or its impact.

1. Map critical user journeys, state changes, integrations, data, and operational dependencies.
2. Identify plausible failure modes using design discussions, changes, known defect patterns, and available production evidence. Mark missing evidence as unknown.
3. Assess likelihood and impact with product, engineering, support, and other relevant stakeholders. Record disagreements and the reason for each rating.
4. Choose treatment: reduce likelihood or impact, transfer or share responsibility where appropriate, avoid the change, or explicitly accept the residual risk. Testing detects problems and increases confidence; it does not by itself fix a defect.
5. Connect each priority risk to test ideas, controls, an owner, and a release decision. Reassess when new evidence arrives.

## A lightweight assessment

Use agreed descriptions rather than pretending ordinal ratings are precise measurements. The following is an example, not a universal scale:

| Level | Likelihood indicator | Impact indicator |
| --- | --- | --- |
| Low | Uncommon conditions with strong, verified controls | Limited, recoverable inconvenience |
| Medium | Plausible under ordinary use or uncertain controls | Significant disruption or manual recovery |
| High | Likely under expected conditions, or known recurring failure | Major user harm, data loss, financial loss, or prolonged outage |

Likelihood is an estimate for a **specified scenario and exposure period**. It is not the probability that a test will fail. Impact depends on who is affected, the duration, reversibility, and downstream consequences. An unknown is not automatically low: record it and investigate. If harm could be severe, involve the relevant decision-makers even when likelihood is uncertain or apparently low.

Use the ratings to begin a conversation about priority, not to produce a mathematically meaningful score. Multiplying ordinal categories can create false precision and hide a severe but less likely outcome. Compare rationale, uncertainty, dependencies, and available mitigation before ordering work.

## Worked example: retrying a payment

**Fictional scenario:** A customer submits a payment, loses connectivity before seeing the response, then retries. The application may create a second charge if retries are processed as new transactions. No actual incident or root cause is implied.

| Item | Example assessment |
| --- | --- |
| Harm | Duplicate charge, customer distress, support and refund work |
| Likelihood | Unknown until retry behavior, traffic patterns, and controls are examined |
| Impact | High for an affected customer; business exposure depends on frequency and recovery |
| Assumptions | The client may retry; the service may support an idempotency mechanism; neither is verified |
| Owners | QA coordinates evidence; payment engineering owns technical remediation; product owns the release decision |

### Investigation and coverage

- Confirm the intended payment contract and how a client identifies a logical transaction. Establish what is expected when a request times out after the server has acted.
- In an authorized sandbox using synthetic data, interrupt the response after submission and retry the same logical payment. Inspect sanitized client, service, and payment-provider evidence to determine how many charges were actually created.
- Repeat with a new logical payment, concurrent retries, app restart, delayed responses, and a provider error. Check that the user sees an accurate state and has a recovery path.
- Check the relevant boundary conditions, such as identifier scope and retention, against the actual system contract. Do not infer that a mechanism is correct just because a single retry passed.
- Record environment, test data, request correlation, observations, and limitations. Distinguish a verified duplicate charge from a hypothesis about its cause.

Test results might expose a defect, support a hypothesis, or leave the outcome inconclusive. A fix requires separate verification, including regression coverage and inspection of any side effects. Never perform destructive or financial experiments against real accounts without authorization and appropriate controls.

## Release decisions and residual risk

For each important risk, report: the scenario and potential impact; what was tested and observed; unresolved defects; controls and their evidence; untested conditions; confidence and assumptions; and the person accountable for accepting or mitigating remaining risk. A release decision belongs to the designated decision-maker, not automatically to QA. Revisit accepted risk when exposure, architecture, or evidence changes.

## Review checklist

- [ ] Risks describe a condition, failure, and user or business harm.
- [ ] Ratings include a rationale, evidence, exposure, uncertainty, and an owner.
- [ ] High-impact scenarios receive attention even when likelihood is unclear.
- [ ] Test depth and order reflect risk, dependencies, and available time.
- [ ] Observations, suspected causes, and confirmed causes are clearly separated.
- [ ] Coverage, unresolved issues, controls, and residual risk are visible to the release decision-maker.
- [ ] Risks are reassessed after significant changes or new evidence.

## References

- [ISTQB Certified Tester Foundation Level syllabus v4.0.1, section 5.2](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=51) — risk concepts and how product risk affects testing.
- [NIST glossary: qualitative assessment](https://csrc.nist.gov/glossary/term/qualitative_assessment) — qualitative categories. The example scale above is a project recommendation, not a prescribed NIST scale.
