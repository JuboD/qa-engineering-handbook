# Root-cause verification and regression design

**Audience:** QA engineers investigating reproducible or intermittent failures with developers and service owners.

A useful causal explanation predicts when a failure will occur, explains the observed evidence, and survives attempts to disprove it. A successful workaround alone does not establish the underlying cause.

## Separate the causal layers

| Layer | Question |
| --- | --- |
| Symptom | What observable contract was violated? |
| Trigger | What input, state, or event exposed the failure? |
| Mechanism | Which behavior produced the incorrect outcome? |
| Contributing condition | What made the mechanism possible or more likely? |
| Prevention gap | Why did existing controls fail to detect or prevent it? |

Avoid treating the first suspicious log entry or the last changed component as a confirmed cause. Multiple contributing conditions may be necessary. Record uncertainty explicitly when evidence is incomplete.

## Design a discriminating experiment

1. Establish the expected behavior from an agreed contract and select an independent outcome oracle.
2. Reproduce the failure on an identified baseline with synthetic data and record the relevant configuration.
3. Form competing hypotheses and write a predicted observation for each before testing.
4. Change one relevant factor at a time where feasible; otherwise document interactions and confounders.
5. Compare positive and negative controls, including a condition expected to reproduce the failure.
6. Inspect the mechanism using authorized traces, state snapshots, or code review.
7. Repeat under equivalent conditions and record contradictory evidence rather than discarding it.

Use an isolated environment for fault injection, instrumentation, or intentionally broken builds. Never reintroduce a defect into production merely to prove causality.

## Fictional example: stale search results

A fictional catalog app issues asynchronous search requests. Its contract requires the visible results to correspond to the latest submitted query, even when earlier requests finish later. All observations below are stipulated teaching data, not results from a real system.

The tester submits query A and then query B. Results for B appear first, followed by results for A while the search field still shows B.

| Hypothesis | Discriminating experiment | Illustrative observation |
| --- | --- | --- |
| Service returns incorrect data | Inspect response payloads for both queries | Each response contains the correct query results |
| Cache key omits query | Disable cache in the isolated fixture | Failure persists |
| Client applies stale responses | Force A to finish after B and inspect state updates | A overwrites B after B has been rendered |

In this example, code inspection additionally reveals that the response handler applies every successful response without comparing its request generation to the active query. A controlled scheduler reproduces the failure with reversed completion order and does not reproduce it with ordered completion.

These observations support the stale-response mechanism within the fixture. They do not establish that every search-related defect has the same cause. A missing test for reversed completion order is a prevention gap, not the runtime mechanism.

## Verify the correction

Suppose the proposed correction associates each request with a generation identifier and rejects state updates from obsolete generations. Review every state mutation, including error and loading-state handlers, not just successful results.

Confirmation testing evaluates whether the reported failure has been corrected. Regression testing evaluates unwanted effects of the change on existing behavior. Both are needed here; the original reproduction alone cannot establish that the search workflow remains correct.

| ID | Purpose | Controlled condition | Expected outcome |
| --- | --- | --- | --- |
| RC-01 | Confirmation | A starts, B starts, B completes, A completes | B remains visible |
| RC-02 | Regression | A completes before B | B becomes visible after completion |
| RC-03 | Regression | A fails after B succeeds | No obsolete error replaces B |
| RC-04 | Regression | A completes while B is pending | B loading state is not cleared by A |
| RC-05 | Regression | Latest query fails | Current error and retry remain available |
| RC-06 | Regression | A, B, then A again | Only the latest generation can update results |
| RC-07 | Regression | Search view closes during a request | No update to disposed view or unintended navigation |
| RC-08 | Regression | Account changes while a request is pending | Prior-account results cannot populate the new session |

Use a deterministic fake transport or scheduler to control completion order instead of relying on arbitrary sleeps. Reset the fixture between cases. Assert query identity, visible results, loading and error state, and account ownership where relevant. Cancellation may reduce wasted work, but the test oracle should verify the observable contract rather than assume cancellation always prevents late callbacks.

Run the original failing case against the baseline and corrected build where safe. If it cannot be reproduced on the baseline, report the limitation rather than claiming a demonstrated fail-to-pass transition.

## Select regression scope by impact

Trace the changed handler to its callers, shared state, cache, session lifecycle, and error paths. Prefer a deterministic component test for event ordering, an integration test for transport and state coordination, and a small end-to-end check for user-visible behavior. Add device or browser variants when platform differences materially affect risk.

For intermittent failures, report the observed failure count and total attempts, environment, and scheduling conditions. Zero failures in a finite sample does not prove elimination. Prefer controlled triggering over merely increasing repetition.

## Investigation and closure record

| Field | Required evidence |
| --- | --- |
| Failure and contract | Expected and actual outcomes |
| Baseline | Build, configuration, fixture, reproduction |
| Hypotheses | Predictions, experiments, observations, rejected alternatives |
| Mechanism | Evidence supporting the causal explanation and remaining uncertainty |
| Correction | Change identifier and affected components |
| Confirmation | Baseline and corrected-build outcomes |
| Regression | Selected risks, test results, exclusions |
| Prevention | Durable test or control, owner, follow-up |

## Review checklist

- [ ] The failure, trigger, mechanism, and contributing conditions are distinguished.
- [ ] Competing explanations were evaluated against evidence.
- [ ] The correction addresses the mechanism rather than only hiding the symptom.
- [ ] Confirmation and regression results are recorded separately.
- [ ] Assertions cover durable or externally observable outcomes where relevant.
- [ ] Unexecuted tests, residual risks, and causal uncertainty are explicit.
- [ ] A maintainable prevention action has an identified owner.

## Related guides

- [Evidence collection and defect isolation](evidence-collection-and-defect-isolation.md)
- [Defect reporting and severity assessment](defect-reporting-and-severity.md)
- [State transition testing](../02-test-design-techniques/state-transition-testing.md)
- [Test oracles and invariants](../02-test-design-techniques/test-oracles-and-invariants.md)

## References

- [ISTQB CTFL syllabus v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf), sections 1.2.3 and 2.2.3, for root-cause and test terminology. The example and investigation workflow above are original recommendations.
