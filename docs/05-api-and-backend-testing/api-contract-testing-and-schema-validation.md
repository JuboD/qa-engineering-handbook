# API contract testing and schema validation

**Purpose:** Verify that an HTTP API conforms to its published interface and that the contract remains useful to consumers as the service evolves.

**Scope:** Request and response structure, HTTP semantics, status codes, headers, authentication boundaries, negative cases, and compatibility. Examples use a fictional `/v1/orders` API and synthetic data.

## 1. Contract, implementation, and oracle

An API contract is the observable agreement between a provider and its consumers. It can be expressed in an OpenAPI description, prose, examples, or a combination. Treat the published contract as the expected behavior only after confirming that it is the agreed and current source of truth.

Keep three questions separate:

1. **Description validity:** Is the OpenAPI document structurally valid for its declared version?
2. **Conformance:** Do actual requests and responses satisfy the documented interface?
3. **Business correctness:** Does the service enforce domain rules and preserve system invariants?

A schema validator can help answer the first two. It cannot, by itself, prove business correctness, authorization policy, transaction integrity, or the absence of side effects.

## 2. Establish the contract baseline

Before writing tests, record:

- API owner and consumer(s), environment, base URL, and contract version or revision.
- OpenAPI version and the schema dialect used by Schema Objects.
- Authentication schemes, required scopes or roles, and tenant boundaries.
- Supported media types, content encodings, and relevant headers.
- Documented operations, parameters, request bodies, response codes, and response schemas.
- Deprecation policy, compatibility guarantees, and known exceptions.
- Data classification, synthetic fixture strategy, and cleanup procedure.

Resolve ambiguities with the contract owner. Do not silently turn an undocumented assumption into an expected result.

## 3. Validate the description and its examples

For an OpenAPI 3.1 description, inspect at least:

- The `openapi` version field and document structure.
- Unique and correctly formed operation identifiers where used by tooling.
- Path templates, parameter locations, names, and requiredness.
- Request body media types and schemas.
- Response status entries, media types, headers, and schemas.
- Reusable components and reference resolution.
- Security schemes and operation-level security requirements.
- Examples that should conform to the associated schema.

OpenAPI describes an HTTP interface and uses a Schema Object based on JSON Schema Draft 2020-12. Do not assume every OpenAPI version uses identical schema semantics. Run a validator compatible with the declared OpenAPI version and dialect.

A valid description is not proof that the running service conforms to it. Pair static description checks with captured or generated request/response tests against a controlled environment.

## 4. Request and response schema test design

For each operation, derive tests from the schema and the operation's semantic contract.

| Dimension | Positive coverage | Negative or boundary coverage |
| --- | --- | --- |
| Required properties | Every required field present | Omit each required field individually |
| Optional properties | Omit optional fields | Supply valid and invalid values |
| Nullability | Explicitly allowed null | Null where the schema excludes it |
| Types | Correct primitive, object, or array type | Wrong type, including numeric string vs number |
| Bounds | Minimum and maximum accepted values | Just below and above each bound |
| Strings | Length and format examples | Empty, overlong, malformed, unsupported format |
| Arrays | Empty and representative valid arrays | Too few/many items, duplicate items if constrained |
| Enumerations | Every supported enum value | Unknown or wrong-case value where case-sensitive |
| Objects | Declared property combinations | Unknown properties according to the contract |
| References | Valid referenced schema | Missing, invalid, or unresolved reference in description |

### Required, optional, nullable, and unknown are different

- A property not listed in `required` is optional; that does not automatically mean it accepts `null`.
- A property can be required and nullable, optional and non-nullable, or optional and nullable.
- In JSON Schema, `required` controls presence. A union including `"null"` controls whether null is a valid value.
- `additionalProperties` controls whether object properties not listed under `properties` are accepted or constrained. Do not assume unknown fields must always be rejected; verify the actual schema and compatibility policy.

Illustrative JSON Schema fragment for a request body:

```json
{
  "type": "object",
  "properties": {
    "customerNote": {
      "type": ["string", "null"],
      "maxLength": 240
    },
    "currency": {
      "type": "string",
      "enum": ["USD", "EUR"]
    },
    "items": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "properties": {
          "sku": { "type": "string", "minLength": 1 },
          "quantity": { "type": "integer", "minimum": 1, "maximum": 20 }
        },
        "required": ["sku", "quantity"],
        "additionalProperties": false
      }
    }
  },
  "required": ["currency", "items"],
  "additionalProperties": false
}
```

This fragment is a teaching example, not a complete API specification. It makes `customerNote` optional and nullable, while `currency` and `items` are required.

### Example test matrix

| ID | Input variation | Expected contract result |
| --- | --- | --- |
| SCH-01 | Valid required fields; omit customerNote | Accepted according to operation contract |
| SCH-02 | customerNote is null | Accepted because null is explicitly in the type union |
| SCH-03 | customerNote exceeds maxLength | Rejected with the documented validation response |
| SCH-04 | currency is not in the enum | Rejected with documented validation behavior |
| SCH-05 | items is empty | Rejected because minItems is 1 |
| SCH-06 | quantity is 0 or 21 | Rejected at the documented bounds |
| SCH-07 | quantity is the string "2" | Rejected as a type mismatch unless coercion is explicitly part of the contract |
| SCH-08 | Unknown top-level property | Rejected by this example schema's additionalProperties setting |
| SCH-09 | sku is omitted from an item | Rejected because sku is required |
| SCH-10 | Valid schema but unavailable SKU | Schema may pass; business-rule response must match the operation contract |

The expected HTTP status and error body for invalid input must come from the API's documented error contract. Do not assume every provider uses the same validation status or error format.

## 5. HTTP method and status semantics

Assert method semantics, not merely that a request returns some 2xx response.

| Method | Core test concern |
| --- | --- |
| GET | Retrieves the selected representation; verify query behavior and absence of unintended state changes |
| HEAD | Behaves like GET for response metadata without response content |
| POST | Exercises resource-specific processing; repeated calls may have additional effects unless the application contract defines idempotency |
| PUT | Tests replacement semantics and idempotent intended effect |
| PATCH | Tests the documented partial-update media type and patch semantics |
| DELETE | Tests removal semantics, repeat behavior, and resulting resource state |
| OPTIONS | Tests advertised communication options where supported |

RFC 9110 defines HTTP method semantics and status-code classes. In particular, do not equate transport success with business success: a response status describes the HTTP result, while the response body and resulting resource state may require additional assertions.

Useful status classes to cover include:

- **2xx:** success variants, including creation, no-content, and accepted-but-not-yet-completed workflows where applicable.
- **3xx:** redirects and cache validation behavior when part of the API contract.
- **4xx:** malformed requests, unauthenticated or unauthorized requests, missing resources, conflicts, and validation failures.
- **5xx:** server-side failure behavior and safe client handling.

Do not hard-code a universal status mapping for every domain error. Assert the status and error representation documented for that operation.

## 6. Authentication and authorization matrix

Authentication proves a caller's identity; authorization determines whether that identity may perform the requested action. Test them independently.

| Caller context | Operation | Expected result |
| --- | --- | --- |
| No credentials | Protected read | Authentication failure according to contract |
| Expired or malformed credential | Protected write | Authentication failure; no state change |
| Valid identity, missing required permission | Restricted operation | Authorization failure; no state change |
| Authorized owner | Read own resource | Permitted response |
| Authenticated different user | Read another user's private resource | Denied without disclosing protected data |
| Wrong tenant or scope | Tenant-scoped operation | Denied according to isolation policy |
| Authorized role | Allowed operation | Permitted response and expected state transition |

Use dedicated synthetic accounts and disposable resources. Never put real credentials, bearer tokens, customer identifiers, or personal data in examples, logs, screenshots, or committed collections. Redact secrets before retaining request evidence.

## 7. Compatibility and change detection

A contract change can be syntactically valid and still break consumers. Review changes from the consumer's perspective.

Check for:

- Removed or renamed paths, methods, parameters, headers, or response fields.
- New required request fields or newly restrictive validation.
- Narrowed enums, bounds, formats, or accepted media types.
- Changed status codes or error response shapes.
- Changed authentication requirements or scopes.
- Changed meaning of an existing field without a name or type change.
- Changes to pagination, sorting, filtering, ordering, or default behavior.

A new optional response property is often easier for tolerant consumers to handle than a new required request property, but compatibility depends on consumer behavior and the documented policy. Unknown-field handling, generated client behavior, and strict schema validators can change the practical impact.

Use a diff tool for OpenAPI descriptions as a review aid, then validate important changes with consumer-oriented tests. A tool's classification of a change as breaking or non-breaking is not a substitute for contract and consumer analysis.

## 8. Negative, resilience, and data-integrity scenarios

Add operation-specific tests for:

- Missing, duplicated, malformed, and conflicting parameters.
- Unsupported content types and unacceptable response media types.
- Invalid JSON, truncated bodies, and oversized payloads within safe test limits.
- Repeated requests, duplicate submissions, and documented idempotency behavior.
- Concurrent updates and stale version or ETag conditions where supported.
- Pagination boundaries, stable ordering, and continuation tokens.
- Rate limits and retry guidance without creating load against production.
- Dependency failure, timeout, and partial completion behavior.
- Error responses that do not leak stack traces, secrets, or cross-tenant data.

For non-idempotent operations, do not assume a client can safely retry after a timeout. RFC 9110 distinguishes idempotent method semantics; application-level idempotency keys and replay rules must be explicitly specified and tested.

## 9. Practical execution workflow

1. Identify the authoritative contract revision and target environment.
2. Validate the OpenAPI document and resolve references.
3. Build an operation inventory with request, response, security, and state-change expectations.
4. Generate positive and negative schema cases from requiredness, types, bounds, enums, and object rules.
5. Add HTTP semantics, authorization, and business-invariant assertions.
6. Execute against a controlled environment using synthetic fixtures.
7. Capture sanitized request/response evidence, correlation identifiers, and resulting state.
8. Compare observed behavior with the contract; classify each discrepancy as a description defect, implementation defect, consumer assumption, or unresolved ambiguity.
9. Run compatibility checks against the previous released contract and representative consumer expectations.
10. Record exclusions, untested operations, environment limitations, and residual risk.

## 10. Reusable API operation test record

| Field | Record |
| --- | --- |
| Contract revision and operation ID | |
| Method and path | |
| Environment and service version | |
| Authentication identity and permission context | |
| Preconditions and synthetic fixture | |
| Request headers, parameters, and body | |
| Expected status, headers, and response schema | |
| Expected business outcome and state invariant | |
| Actual result and sanitized evidence | |
| Negative and boundary cases covered | |
| Consumer compatibility impact | |
| Defect references and unresolved questions | |
| Cleanup and residual risk | |

## 11. Review checklist

- [ ] Contract source and version are agreed and recorded.
- [ ] OpenAPI document validates against its declared version.
- [ ] References resolve and examples are consistent with schemas.
- [ ] Required, optional, nullable, and unknown properties are distinguished.
- [ ] Request and response schemas are tested independently.
- [ ] Method semantics and documented status codes are asserted.
- [ ] Authentication and authorization are tested separately.
- [ ] Cross-user and cross-tenant access boundaries are covered.
- [ ] Business rules and state invariants have oracles beyond schema validation.
- [ ] Retry and idempotency behavior is explicitly specified and tested.
- [ ] Compatibility is reviewed from consumer behavior, not only schema diff output.
- [ ] Evidence is sanitized and fixtures are cleaned up.
- [ ] Untested operations, exclusions, and residual risks are visible.

## References

- [OpenAPI Specification 3.1.1](https://spec.openapis.org/oas/v3.1.1.html) — interface description, operations, media types, and Schema Object.
- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) — method semantics, idempotency, and status codes.
- [JSON Schema: Objects](https://json-schema.org/understanding-json-schema/reference/object) — required properties and additional properties.
- [JSON Schema: Types](https://json-schema.org/understanding-json-schema/reference/type) — type and null handling.

The API, examples, values, and test cases in this guide are fictional original training material. Standards are referenced for technical accuracy; this guide does not reproduce their text.
