# Equivalence partitioning

**Audience:** QA engineers designing functional or API tests. **Prerequisites:** familiarity with requirements and test conditions.

Equivalence partitioning (EP) groups values by the behavior the specification predicts. Select representative values from each group to reduce redundant tests while retaining a rationale for coverage. The grouping is an assumption about behavior, not proof that every member produces the same result.

## Design method

1. Identify the input or configuration and its complete domain.
2. Determine the behavior expected for each category.
3. Divide the domain into mutually exclusive, nonempty groups.
4. Choose representatives from accepted and rejected categories.
5. Add boundaries, interactions, or additional representatives when the risk justifies them.

## Fictional example: API pagination

Assume a catalog endpoint accepts an optional query parameter named `limit`. The agreed contract is: absent defaults to 20; a single ASCII decimal integer from 1 through 100 is accepted; zero and larger-than-100 values are rejected; negative values are rejected; malformed strings and repeated parameters are rejected. Leading zeroes are rejected except for the single value `0`.

These are illustrative requirements, not universal HTTP or API rules. The following groups apply to the decoded query parameters.

| ID | Partition | Representative | Expected outcome |
| --- | --- | --- | --- |
| EP-01 | Parameter absent | No limit parameter | Default to 20 |
| EP-02 | Canonical integer 1–100 | 42 | Return at most 42 items |
| EP-03 | Canonical integer zero | 0 | Reject with contract-defined validation error |
| EP-04 | Canonical positive integer above 100 | 150 | Reject |
| EP-05 | Canonical negative integer | -5 | Reject |
| EP-06 | Other single value (including empty) | abc | Reject |
| EP-07 | Multiple limit parameters | limit=5&limit=6 | Reject |

A response may contain fewer items than the requested limit because fewer matching records remain. Validate the response structure, ordering where specified, and pagination metadata, not just array length.

Malformed values such as whitespace, decimal fractions, exponential notation, leading zeroes, Unicode digits, and strings beyond the parser's numeric range are useful additional probes within or alongside the model. Large values still belong to their specified lexical category; implementation limits may reveal a reason to refine the model.

## Coverage and limitations

If six of the seven defined partitions have been exercised, the partition coverage for this model is 6/7, approximately 85.7%. A representative that exposes a defect still counts as exercised; pass rate is a separate measure.

For multiple independent inputs, covering each identified partition once does not establish coverage of their combinations. Add explicit interaction tests for risks such as permission scope combined with page size or filtering.

## Investigation and regression

When a rejected value is unexpectedly accepted, compare the original URL, decoded value, gateway behavior, application parsing, validation response, and returned data. Client coercion, parser normalization, and missing validation are competing hypotheses.

Capture the smallest reproducible input. Add regression checks for the affected group, its nearby boundaries, and representative accepted values. Verify rejection does not expose unrelated data or trigger unintended writes.

## Checklist

- [ ] The input domain and parser assumptions are explicit.
- [ ] Partitions do not overlap and include rejected categories.
- [ ] Each representative has an expected result and coverage ID.
- [ ] Extra probes target plausible differences within a group.
- [ ] Interaction risks and boundary values receive separate coverage.
- [ ] Coverage denominators and actual results are reported separately.

## Related topics

- [Boundary value analysis](boundary-value-analysis.md)
- [Decision tables](decision-tables.md)

## References

- [ISTQB CTFL syllabus v4.0.1, section 4.2.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf#page=39) — established partitioning and coverage concepts. The API contract and examples are original.
