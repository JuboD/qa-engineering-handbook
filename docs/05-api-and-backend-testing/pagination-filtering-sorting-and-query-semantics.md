# Pagination, Filtering, Sorting, and Query-Semantics Testing

## Purpose

Collection endpoints can return valid JSON while still omitting records, repeating records across pages, applying filters inconsistently, sorting nondeterministically, or exposing data outside the caller's authorized scope.

This guide presents a contract-driven approach to testing list and search APIs. It uses a fictional inventory catalogue with synthetic records. Parameter names, defaults, limits, token lifetime, and consistency guarantees are examples only; assert the behavior documented by the API under test.

## 1. Establish the query contract

Before testing, extract the operation contract and record:

- Supported filters, operators, value types, case sensitivity, and null semantics.
- Sortable fields, direction syntax, default order, and tie-breaking behavior.
- Pagination model: offset/limit, page number, cursor/token, or another documented form.
- Default and maximum page size, behavior for zero/negative/oversized values, and empty-page semantics.
- Whether total counts are exact, estimated, omitted, or evaluated against a snapshot.
- Whether repeated query parameters are allowed and how arrays/objects are serialized.
- Whether filters, sort order, and page size may change while following a continuation token.
- Authorization scope and tenant boundary applied to every page.
- Consistency model when records are inserted, updated, or deleted during traversal.
- Error representation and status codes for invalid query arguments.

Do not infer a universal pagination contract. OpenAPI describes parameter locations and serialization, but the API's own contract must define business semantics such as defaults, maximums, stable ordering, and token expiration.

## 2. Pagination strategies and failure modes

### Offset pagination

A request such as **?offset=40&limit=20** selects a window based on a position in an ordered result set.

Test:

- Offset zero, first valid offset, last partial page, and offset beyond the end.
- Negative, malformed, non-integer, and excessively large values.
- Limit omitted, zero, one, maximum, above maximum, and invalid values.
- Whether the server rejects, clamps, or defaults invalid/out-of-range values exactly as documented.
- Whether adjacent pages contain duplicates or omissions when the underlying collection changes.
- Whether large offsets remain within documented latency and resource budgets.

Offset pagination can shift when rows are inserted or removed before the current offset. That behavior is not automatically a defect if the contract permits a live view; it is a defect when the API promises snapshot-like traversal or stable continuation.

### Cursor or page-token pagination

A request such as **?page_size=20&page_token=...** asks the service to continue from a token.

Test:

- Missing, empty, malformed, expired, tampered, and unknown tokens.
- Token reuse and replay, according to the documented contract.
- Continuation with the same filter and sort arguments.
- Changed filters or sort order between pages.
- Page-size changes between requests, if supported.
- Tokens issued to one principal or tenant and presented by another.
- Tokens that encode stale or deleted positions.
- The terminal page and the exact signal that indicates there are no more results.

Tokens should not act as authorization credentials. Authorization must be applied to each request, including requests containing a valid continuation token. If tokens are specified as opaque, clients must not depend on their internal representation.

### Stable ordering and keyset pagination

Pagination requires a deterministic order. Sorting only by a non-unique field, such as created timestamp, can leave ties in an unspecified order. A robust contract may define a unique tie-breaker such as record ID.

Example order:

~~~sql
ORDER BY created_at DESC, id DESC
~~~

A keyset continuation can then use the last observed tuple rather than a row count:

~~~sql
WHERE (created_at, id) < (:last_created_at, :last_id)
ORDER BY created_at DESC, id DESC
LIMIT :page_size
~~~

This is illustrative SQL; tuple comparison support and null ordering vary by database. Verify the actual query semantics and index strategy for the deployed database.

Test equal sort values, nulls, precision boundaries, ascending/descending directions, and records inserted around the continuation boundary. Confirm that the continuation predicate matches the declared sort order.

## 3. Build a pagination test matrix

| Scenario | Stimulus | Expected oracle |
| --- | --- | --- |
| Empty collection | Query a collection with no matching records | Empty result in the documented response shape |
| Exact page | Request a page whose size equals the remaining record count | Correct records and documented terminal-page signal |
| Partial page | Request more records than remain | All remaining matches, no fabricated records |
| Beyond end | Request a position after the final record | Documented empty-page behavior |
| Page-size boundaries | Omit, set zero, one, maximum, above maximum, negative | Contract-defined default, coercion, or validation error |
| Duplicate boundary | Use records with identical primary sort values | Stable tie-breaker prevents accidental duplicates or omissions |
| Concurrent insert | Insert a record before the current offset/cursor | Behavior matches live-view or snapshot contract |
| Concurrent delete | Delete a record already returned or not yet returned | No violation of documented traversal semantics |
| Token replay | Reuse a previously valid token | Defined replay behavior without bypassing authorization |
| Token tampering | Modify one token character | Safe rejection; no internal details or data leakage |
| Token cross-tenant | Present another tenant's token | Authorization still prevents cross-tenant access |
| Changed query | Continue with altered filters or sort | Accept or reject according to the token contract |

## 4. Test filter semantics

Filters must be tested as a language, not merely as a collection of happy-path parameters.

For every filter, define:

- Data type and accepted syntax.
- Inclusive/exclusive boundary behavior.
- Case sensitivity and Unicode normalization expectations.
- Null, missing, empty-string, and empty-array behavior.
- Repeated parameter behavior: combine with AND, OR, or reject.
- Unknown filter behavior.
- Invalid operator and incompatible type behavior.
- Interaction with other filters and authorization scope.

Example synthetic request:

~~~http
GET /v1/items?status=active&category=books&created_after=2026-01-01
Accept: application/json
~~~

A test should verify the complete predicate, not just that the response is non-empty. For each returned item, assert every requested condition. Also verify that known matching fixtures are not omitted.

### Filter-composition cases

| Filter A | Filter B | What to verify |
| --- | --- | --- |
| Status | Category | Correct conjunction or documented alternative |
| Minimum price | Maximum price | Inclusive/exclusive boundaries and min greater than max |
| Created-after | Created-before | Timezone, precision, and equal-boundary behavior |
| Repeated status | Repeated status | Defined array semantics or explicit rejection |
| Null field | Equality filter | Distinguish null from absent and empty |
| Unknown field | Valid filter | Reject or ignore only as documented; do not silently broaden access |

Use fixtures that make incorrect predicates visible. Include active and inactive items in multiple categories, values exactly on numeric boundaries, and timestamps immediately before, at, and after a time boundary.

## 5. Test sorting semantics

Verify:

- Default sort when no sort parameter is supplied.
- Each supported field and direction.
- Multiple sort keys and their precedence.
- Deterministic tie-breaking for equal values.
- Null placement: first, last, or database-defined only if explicitly part of the contract.
- Case and locale behavior for strings.
- Numeric sorting versus lexical sorting, for example 2 versus 10.
- Timestamp timezone and precision behavior.
- Unsupported fields, malformed direction, and duplicate sort keys.
- Whether sorting is applied before pagination.

A common defect is sorting each page independently after pagination. Detect it by combining records whose values are deliberately out of order across page boundaries and verifying that concatenated pages follow the global ordering contract.

Never assume the database's default null ordering or collation is portable across database engines.

## 6. Query serialization and encoding

OpenAPI 3.1.1 defines query parameter serialization through fields such as style and explode. A client and server that disagree about array or object encoding can interpret the same URL differently.

For each array/object query parameter, test the serialization actually declared by the API contract, including:

- Repeated keys, for example **status=active&status=pending**.
- Delimited values where specified.
- Encoded spaces, plus signs, commas, ampersands, percent signs, brackets, and Unicode.
- Empty values versus omitted parameters.
- Duplicate parameter names and parameter ordering if the implementation incorrectly depends on order.
- Values containing reserved characters after exactly one decoding pass.

Use an HTTP client that preserves the intended query representation. Do not manually concatenate untrusted values into a URL. Verify that decoding does not turn data into additional parameters or alter filter meaning.

## 7. Validate errors and resource limits

Invalid query input should fail predictably and safely.

Test malformed values, unsupported operators, unknown sort fields, invalid token combinations, excessive filter counts, overly long values, and resource-intensive queries. Verify:

- Status code and response media type match the published contract.
- Error body is machine-readable where promised.
- The response does not expose SQL, stack traces, secrets, or internal infrastructure details.
- Rejected queries do not mutate data.
- Rate limits, timeouts, and maximum complexity controls behave as documented.
- Error responses do not disclose whether a protected record exists when that would violate the security model.

If the API uses RFC 9457 Problem Details, validate the application/problem+json representation and its documented extensions. Do not parse the human-readable detail field as a machine contract.

## 8. Security and tenant-isolation checks

Pagination and filters are not authorization controls.

For each principal/role/tenant combination, verify that:

- The server applies authorization before returning records.
- Filters cannot widen the caller's permitted scope.
- Total counts do not reveal unauthorized records.
- Continuation tokens cannot be used to access another tenant's data.
- Sorting and filtering on restricted fields do not reveal sensitive values through ordering or error differences.
- Cached pages are partitioned by all relevant authorization dimensions.
- Changing page size, filter order, or sort order does not bypass access checks.

Use separate synthetic tenants with intentionally overlapping identifiers and similar record values. Assert both returned records and metadata such as counts and continuation signals.

## 9. Consistency while traversing a collection

A list endpoint may represent a live collection or a snapshot. The contract should state which model applies, if clients depend on it.

For a live collection, concurrent writes can change later pages. Test and document the permitted behavior rather than assuming a stable snapshot.

For snapshot traversal, verify that all pages represent the same logical view, that the snapshot identifier or token remains valid for the promised period, and that expiration is handled safely.

Record the source-of-truth state before and after traversal. Include inserts, updates that change filter membership, and deletes around page boundaries. A result difference is only a confirmed defect when it violates the stated consistency contract.

## 10. Fictional investigation: records missing between pages

**Symptom:** A synthetic client requests two consecutive pages of active inventory items. One expected item is absent from the combined result.

**Initial hypotheses (not findings):**

1. The API sorts only by a non-unique timestamp.
2. A record was inserted before an offset-based page boundary.
3. A filter is applied inconsistently between page requests.
4. The client serializes a repeated filter differently on the second request.
5. The read model changed during traversal.
6. The test fixture or expected dataset is incorrect.

**Controlled investigation:**

1. Freeze or snapshot the synthetic fixture if the environment supports it.
2. Record the exact URL, decoded query parameters, sort order, and page metadata for every request.
3. Query the authoritative dataset using the same filter and sort semantics.
4. Repeat with a unique tie-breaker and compare the concatenated pages.
5. Repeat with cursor pagination if supported, keeping all query arguments constant.
6. Introduce a controlled insert/update between page requests to characterize live-view behavior.
7. Compare server-side query logs or traces only where authorized and available.

**Finding format:** Separate observations from explanation. Example: “Two records shared the same created timestamp. Repeated requests returned them in different relative order, and one record was omitted from the combined pages. Adding the documented unique ID tie-breaker made the sequence deterministic in the controlled fixture.” This supports the ordering hypothesis; confirm the deployed query and contract before declaring root cause.

## 11. Reusable query-test record

~~~text
Endpoint and API version:
Contract / OpenAPI operation:
Environment and build:
Principal / role / tenant fixture:
Dataset or snapshot identifier:
Filter expression:
Sort expression and tie-breaker:
Pagination strategy:
Page size / offset / token:
Raw request URL (redacted):
Expected result set and ordering:
Observed page contents:
Continuation / total-count metadata:
Concurrent mutations during traversal:
Authorization and tenant-scope assertions:
Expected status / error contract:
Actual result:
Evidence links / trace identifiers:
Hypotheses:
Confirmed findings:
Consistency and timing limitations:
Cleanup performed:
~~~

## 12. Review checklist

- [ ] Defaults, limits, invalid values, and terminal-page behavior are documented.
- [ ] Pagination strategy and consistency model are explicit.
- [ ] Ordering is deterministic, including a unique tie-breaker where required.
- [ ] Page boundaries are tested with equal sort values and partial final pages.
- [ ] Inserts, updates, and deletes during traversal are covered.
- [ ] Filter types, boundaries, nulls, repeated parameters, and composition are tested.
- [ ] Sorting covers direction, multiple keys, nulls, collation, and global ordering.
- [ ] Query arrays and objects match the declared serialization.
- [ ] Malformed and resource-intensive queries fail safely.
- [ ] Counts, tokens, and page contents respect authorization and tenant boundaries.
- [ ] Cursor tokens are not treated as authorization credentials.
- [ ] Evidence distinguishes contract violations from permitted live-data changes.

## References

- [OpenAPI Specification 3.1.1 — Parameter Object](https://spec.openapis.org/oas/v3.1.1.html#parameter-object) — query parameter schema, style, explode, and serialization.
- [Google API Improvement Proposal 158 — Pagination](https://google.aip.dev/158) — one published pagination design, including page-size behavior, opaque page tokens, and authorization requirements. This is API design guidance, not a universal HTTP requirement.
- [RFC 9457 — Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html) — machine-readable HTTP API error representations.

Pagination, filtering, sorting, and consistency behavior are API-contract decisions. Validate the exact contract and deployed implementation; do not treat one provider's conventions as universal requirements.
