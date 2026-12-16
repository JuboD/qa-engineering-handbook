# Installation, updates, and data migration

**Audience:** Mobile QA engineers evaluating release compatibility and persistent data integrity.

Clean installation and in-place updates exercise different paths. Updates may encounter old schemas, cached settings, pending operations, and existing permissions. Test the actual supported distribution and upgrade paths, not only a development build installed over a recent version.

## Establish the upgrade contract

Record source and target build, OS, distribution channel, schema version, storage, account state, and supported upgrade paths. Identify durable, reconstructible, and intentionally removed data.

Apple Core Data can infer migrations for compatible model changes; more complex changes may require explicit migration logic. A successful store open does not establish semantic preservation. Test values, relationships, constraints, and subsequent writes independently.

## Fictional scenario: offline reading library

Version 1 stores book identity, title, and reading position. Version 2 adds a non-null synchronization state. The agreed migration assigns pending to unconfirmed local records and synced to confirmed records.

| Book ID | Position before | Source confirmation | Expected position | Expected state |
| --- | --- | --- | --- | --- |
| book-a | 17 | Confirmed | 17 | synced |
| book-b | 42 | Not confirmed | 42 | pending |

Compare the complete set of identities, positions, and synchronization states after migration. Verify subsequent edits persist across restart and synchronization does not create duplicate logical records. Count equality alone cannot detect swapped values.

## Upgrade matrix

| ID | Condition | Expected evidence |
| --- | --- | --- |
| UP-01 | Clean target installation | Valid initial schema and onboarding |
| UP-02 | Previous release to target | Durable data and settings preserved |
| UP-03 | Oldest supported release to target | Complete supported migration path |
| UP-04 | Empty source store | Valid empty target store |
| UP-05 | Mixed synced and pending records | Correct mapping and identity preservation |
| UP-06 | Offline first launch after update | Local data accessible per contract |
| UP-07 | Controlled interruption during migration | Recoverable state without silent data loss |
| UP-08 | Insufficient storage on test device | Safe failure or recovery per contract |
| UP-09 | Repeated launch after migration | No repeated destructive transformation |
| UP-10 | Unsupported source version | Explicit recovery behavior |
| UP-11 | Reinstall with platform restore enabled | Restored data distinguished from clean state |
| UP-12 | New client against supported older service | Compatible behavior or explicit version handling |

Use isolated test devices or stores for interruption and storage pressure. Downgrade is a separate compatibility question; do not assume the distribution channel or schema supports it.

## Investigation procedure

1. Capture the synthetic source fixture and schema before updating.
2. Install the target using the supported update mechanism without clearing data.
3. Record first-launch diagnostics and resulting schema version.
4. Compare semantic data and relationships with expected values.
5. Restart and exercise new writes, reads, and synchronization.
6. Reproduce failures with the smallest affected fixture and exact version path.

If records disappear, destructive fallback, incorrect mapping, account filtering, and synchronization overwrites are competing hypotheses. Compare local stores before and after migration with authorized service state before attributing cause. Never publish real user databases.

## Release checklist

- [ ] Supported source versions and upgrade paths are explicit.
- [ ] Clean install and update are independently covered.
- [ ] Durable identities, relationships, and pending operations are verified.
- [ ] Interrupted migration and repeated launch are considered.
- [ ] Restore and reinstall behavior are distinguished.
- [ ] Recovery and rollback limitations are documented.

## Related guides

- [Lifecycle and state restoration](lifecycle-and-state-restoration.md)
- [Test oracles and invariants](../02-test-design-techniques/test-oracles-and-invariants.md)

## References

- [Apple: Migrating your data model automatically](https://developer.apple.com/documentation/coredata/migrating-your-data-model-automatically)
- [Apple: Staged migrations](https://developer.apple.com/documentation/coredata/staged-migrations)
