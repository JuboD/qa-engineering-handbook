# Test levels and test types

**Audience:** QA engineers selecting where and how to evaluate behavior.

A test level concerns the scope of evaluation. A test type concerns a quality objective; a test technique concerns how tests are derived. These dimensions complement one another.

## Test levels

| Level | Scope | Example |
| --- | --- | --- |
| Component | Individual unit or module | Verify a discount calculation |
| Component integration | Interactions between internal components | Verify persistence adapter behavior |
| System | Integrated product | Evaluate a complete purchase journey |
| System integration | Interactions between systems | Evaluate provider contracts and callbacks |
| Acceptance | Suitability for intended use | Stakeholder evaluation against agreed needs |

Boundaries depend on architecture. An API check can be component, integration, or system testing depending on what runs and which dependencies are real. A UI check with a simulated backend does not establish behavior of the real service integration.

## Test types and objectives

Functional testing evaluates what the product does. Non-functional objectives include performance, reliability, security, compatibility, usability, and accessibility. Structural testing can use implementation knowledge to derive coverage; other approaches can use specifications or observable behavior.

A test can support several objectives, but each needs appropriate assertions and evidence. Functional success alone does not demonstrate accessibility or performance conformance.

## Fictional scenario: removing a saved article

Assume the product contract requires removed articles to stay absent after refresh, navigation, and renewed authentication.

| Scope | Proposed check |
| --- | --- |
| Component | Apply removal to a list containing target and unrelated entries |
| Component integration | Verify a successful service result updates the store and relevant cache |
| System | Remove through the UI, navigate away, return, and refresh |
| System integration | Evaluate a downstream synchronization event if the architecture uses one |
| Acceptance | Evaluate whether removal and failure recovery are understandable |

If an article returns after refresh, record the deletion response, subsequent read, and rendered state. Stale data, cached responses, and state reconciliation problems are competing hypotheses.

Evaluate expired authorization, offline removal, repeated requests, concurrent edits, and delayed reads. Define the expected result from the actual contract.

## Confirmation versus regression

Confirmation testing evaluates whether the specific defect has been corrected. Regression testing looks for unintended effects of a change. Include the original reproduction, variants of the suspected mechanism, and adjacent behavior where risk warrants.

Choose the lowest useful level for deterministic coverage and add higher-level checks when integration, deployment, or user behavior introduces meaningful risk.

## Practical checklist

- [ ] Test scope, dependency realism, and quality objective are explicit.
- [ ] Assertions correspond to the intended outcome.
- [ ] Relevant negative paths and side effects are assessed.
- [ ] Fix confirmation is distinguished from regression coverage.
- [ ] Differences between test and operational environments are documented.

## References

- [ISTQB CTFL v4.0](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/) — test levels, test types, confirmation, and regression.
