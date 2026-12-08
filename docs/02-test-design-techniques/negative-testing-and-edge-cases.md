# Negative testing and edge-case identification

**Audience:** QA engineers assessing invalid, unexpected, or unusual conditions.

Negative testing evaluates behavior when inputs, actions, dependencies, or permissions do not satisfy the conditions for normal success. Edge cases concern unusual or extreme conditions, which may be valid or invalid. The goal is not simply to provoke an error, but to verify a contract-defined response and safe state.

## Fictional example: profile image upload

Assume a test application permits an authenticated user to upload one PNG or JPEG image of at most 5 MiB (5,242,880 bytes). The file is validated by the service, and the previous avatar is retained until the new image is successfully committed. A second request while the first is pending has a specified last-confirmed-selection-wins policy using selection identity, not response arrival order.

| ID | Condition | Expected result |
| --- | --- | --- |
| N-01 | File has an unsupported format | Reject without replacing prior avatar |
| N-02 | Supported extension but invalid image bytes | Reject without persisting invalid avatar |
| N-03 | Valid image of 5,242,880 bytes | Accept when all other prerequisites hold |
| N-04 | Valid image of 5,242,881 bytes | Reject as too large |
| N-05 | Authorization expires before service accepts write | Contract-defined authorization failure; no unauthorized replacement |
| N-06 | Connection drops before confirmation | Show an accurate recoverable or unconfirmed state; reconcile authoritative result |
| N-07 | Two valid images selected; earlier response arrives last | Earlier response must not replace a newer confirmed selection |
| N-08 | Service returns an unexpected error | Recoverable error; prior avatar remains if no new image committed |

N-03 is a valid boundary case, not a negative test. N-06 requires determining whether the service committed before the interruption; a client timeout alone does not establish failure or absence of a write.

## Risk-driven edge-case search

- **Data:** empty, missing, malformed, duplicated, maximum size, unusual encodings.
- **State:** initial, pending, completed, interrupted, restored, expired.
- **Timing:** delayed, repeated, overlapping, out-of-order, near expiry.
- **Environment:** permissions, connectivity, supported OS versions, resource constraints.
- **Dependencies:** partial success, unavailable service, stale data, inconsistent responses.

These dimensions generate test ideas. Constrain their combinations according to the actual system and evaluate impact before expanding coverage.

## Assert the error and its consequences

Check the response category and body or UI message against the actual contract. Verify authorization and data integrity independently where relevant. Inspect whether the operation created records, replaced existing data, leaked restricted information, entered an unrecoverable state, or triggered repeated background work.

For uploads, filename and reported media type are insufficient evidence of the file's actual contents. File acceptance policies should be assessed in a controlled environment with harmless synthetic fixtures, not untrusted or real malicious files.

## Investigation and regression

Record exact byte length, content type, synthetic fixture identity, authentication state, request/response ordering, and resulting stored and visible state. Separate validation failure, transport failure, and application reconciliation failure; they require different evidence. Do not infer a parser or concurrency defect from a UI error alone.

Include representative valid cases alongside rejection cases so stricter validation does not inadvertently reject legitimate input. Verify both failure recovery and adjacent valid boundaries.

## Checklist

- [ ] Every negative case identifies the violated prerequisite or unexpected condition.
- [ ] The expected failure response and permitted side effects are explicit.
- [ ] Valid boundary and unusual-but-supported conditions are included.
- [ ] Recovery and ambiguous completion are considered.
- [ ] Client and authoritative state are evaluated where relevant.
- [ ] Tests use authorized environments and harmless synthetic fixtures.

## Related topics

- [Equivalence partitioning](equivalence-partitioning.md)
- [Boundary value analysis](boundary-value-analysis.md)
- [Test oracles and invariants](test-oracles-and-invariants.md)

## References

- [OWASP File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) — layered upload validation and protection principles.
- [ISTQB glossary](https://glossary.istqb.org/) — testing terminology.
