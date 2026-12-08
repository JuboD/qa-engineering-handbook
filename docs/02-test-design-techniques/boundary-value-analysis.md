# Boundary value analysis

**Audience:** QA engineers testing ordered limits. **Prerequisites:** [equivalence partitioning](equivalence-partitioning.md).

Boundary value analysis (BVA) selects data around points where the expected behavior changes. It is especially useful for range checks, quotas, time thresholds, resource capacities, and monetary limits. Define the comparison unit and representable values before selecting neighbors.

## Fictional example: game inventory transfer

A game allows a player to transfer 1–10 units of a stackable item in a single operation. For this example, the transfer quantity is a signed integer, and the sender has 20 units available. Assume receiver capacity and all other prerequisites are satisfied.

| Partition | Range | Expected outcome |
| --- | --- | --- |
| P1 | Quantity at most 0 | Reject, no state change |
| P2 | 1–10 | Transfer exactly the requested units |
| P3 | Quantity at least 11 | Reject, no state change |

The adjacent boundary pairs are 0/1 and 10/11. The following sets are deduplicated across the modeled boundaries.

| Coverage approach | Test quantities |
| --- | --- |
| 2-value BVA | 0, 1, 10, 11 |
| 3-value BVA | -1, 0, 1, 2, 9, 10, 11, 12 |

Three-value coverage includes both immediate neighbors of each identified boundary, not only the neighbors of the accepted range endpoints. At a domain extremum, a neighbor may be unavailable; document the actual representable domain.

## Worked test cases

| ID | Quantity | Expected sender | Expected receiver delta | Expected result |
| --- | --- | --- | --- | --- |
| BVA-01 | -1 | 20 | 0 | Reject |
| BVA-02 | 0 | 20 | 0 | Reject |
| BVA-03 | 1 | 19 | +1 | Accept |
| BVA-04 | 2 | 18 | +2 | Accept |
| BVA-05 | 9 | 11 | +9 | Accept |
| BVA-06 | 10 | 10 | +10 | Accept |
| BVA-07 | 11 | 20 | 0 | Reject |
| BVA-08 | 12 | 20 | 0 | Reject |

Reset the inventory to its baseline before each test. A rejected operation should not decrement inventory, create an item, or produce an unintended transaction. For successful operations, the total quantity across sender and receiver must remain unchanged in this simplified transfer model.

## Common failure modes

- Off-by-one comparisons at minimum and maximum quantities.
- Inclusive endpoints implemented as exclusive, or the reverse.
- Negative values interpreted as addition.
- Incorrect rounding or conversion before validation.
- Client and authoritative service enforcing different limits.

These are potential defects, not claims about an actual game.

## Additional boundaries

Test the available sender stock and receiver capacity separately, then test their interactions with the per-operation limit. Add stack splitting, simultaneous transfers, overflow handling, and retry behavior where risk warrants.

For decimal amounts, establish the accepted precision and rounding rules rather than blindly using a delta of one. For time-based rules, establish time zone, clock resolution, and the exact expiry comparison. Invalid syntax belongs to parsing or partition coverage and is not automatically an ordered boundary.

## Investigation and regression

When an endpoint behaves incorrectly, compare the submitted value, normalized representation, validation decision, and resulting state. Isolate the smallest failing boundary and test its neighbors. Preserve the original reproduction and a conservation check in regression coverage.

Report coverage as exercised boundary items divided by the identified boundary items under the chosen approach. Passing every boundary check does not establish complete correctness.

## Checklist

- [ ] The ordered domain, units, and precision are defined.
- [ ] Inclusive and exclusive endpoints are explicit.
- [ ] Adjacent partition boundaries are identified.
- [ ] Test sets match the selected BVA approach.
- [ ] State changes and side effects are checked.
- [ ] Interacting limits and malformed values receive additional coverage.

## References

- [ISTQB CTFL syllabus v4.0.1, section 4.2.2](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=40) — boundary coverage approaches. The inventory model is original.
