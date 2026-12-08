# Pairwise testing

**Audience:** QA engineers designing configuration coverage. **Prerequisites:** a defined parameter model and expected behavior.

Pairwise testing is combinatorial testing at interaction strength two. For each distinct pair of modeled parameters, a suite covers every feasible combination of their values at least once. It reduces the number of configurations compared with the full Cartesian product, but does not establish coverage of all three-way or higher-order interactions, event sequences, or unmodeled values.

## Build the model

1. Identify parameters that may affect behavior and representative values for each.
2. Identify constraints and distinguish impossible configurations from intentionally invalid inputs that should be tested.
3. Generate a covering array, then independently check pair coverage against the feasible domain.
4. Attach a test oracle to each configuration and add targeted scenarios for known higher-order risks.
5. Record the coverage strength, modeled values, constraints, and untested conditions.

## Fictional scenario: mobile notification preferences

A mobile app displays an account notification preference and a system permission state. The scope is a supported iOS or Android installation with a usable Wi-Fi or cellular connection. Assume the four binary parameters below can be independently controlled in this environment.

| Parameter | Values |
| --- | --- |
| Platform | iOS, Android |
| Network | Wi-Fi, Cellular |
| Session | Fresh, Restored |
| System permission | Allowed, Denied |

The exhaustive configuration set has 16 rows. The following eight-row construction uses binary parity to select the fourth parameter; it is an illustrative covering array, not a claim of minimum size.

| Test | Platform | Network | Session | Permission |
| --- | --- | --- | --- | --- |
| PW-01 | iOS | Wi-Fi | Fresh | Allowed |
| PW-02 | iOS | Wi-Fi | Restored | Denied |
| PW-03 | iOS | Cellular | Fresh | Denied |
| PW-04 | iOS | Cellular | Restored | Allowed |
| PW-05 | Android | Wi-Fi | Fresh | Denied |
| PW-06 | Android | Wi-Fi | Restored | Allowed |
| PW-07 | Android | Cellular | Fresh | Allowed |
| PW-08 | Android | Cellular | Restored | Denied |

There are six distinct parameter pairs and four value combinations per pair, giving 24 required pair items. All 24 appear in the table. The eight rows also happen to cover every combination of any three of the four binary parameters, but not all four-way combinations.

### Expected behavior

For every row, verify that the stored account preference is rendered accurately and is not silently rewritten by a session restore. With system permission denied, verify that the client exposes the intended permission-recovery path; with permission allowed, verify that the UI does not incorrectly display a denial warning.

Do not assume OS permission alone guarantees delivery. Device registration, notification payload, account settings, OS policies, and service availability may affect actual delivery. Treat these as separate risk dimensions.

## Independently validate coverage

The following Python example represents each value as 0 or 1. It checks the model, not product correctness.

```python
from itertools import combinations, product

rows = [(a, b, c, a ^ b ^ c) for a, b, c in product(range(2), repeat=3)]
required = {
    (i, j, x, y)
    for i, j in combinations(range(4), 2)
    for x, y in product(range(2), repeat=2)
}
covered = {
    (i, j, row[i], row[j])
    for row in rows
    for i, j in combinations(range(4), 2)
}
assert required == covered
assert len(covered) == 24
```

For a constrained model, derive required pairs only from configurations satisfying the actual constraints. Merely deleting rows from an unconstrained suite can remove required coverage. If an infeasible combination can be submitted through an interface, test its rejection separately.

## Investigation and regression

If restored sessions on cellular exhibit stale permission labels, reproduce the failure with controlled account and OS settings. Compare session restoration events, permission queries, account preference responses, and the rendered state. A cached response or missing lifecycle refresh is a hypothesis, not a confirmed cause.

Include the exact failing configuration, adjacent configuration changes, and the relevant event sequence in regression coverage. Do not rely on an interaction-strength claim to cover timing or persistence.

## Checklist

- [ ] Parameters, representative values, and constraints are explicit.
- [ ] Feasible pair coverage is independently verified.
- [ ] Every row has a meaningful oracle.
- [ ] Higher-order, boundary, stateful, and negative scenarios are considered separately.
- [ ] Coverage and observed pass/fail outcomes are reported separately.

## References

- [NIST SP 800-142, Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final) — interaction-strength coverage and covering-array methods.
- [NIST combinatorial testing project FAQ](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software/faqs) — practical scope and limitations.
