# QND 0.2 — Room Foundation Slice

**Status:** implementation opened in PR #3; CI/device verification pending.

## Decision

The Android client remains local-first. Room/SQLite is the canonical store for current on-device entity and task records. No remote service or Python backend is introduced in this slice.

The first schema deliberately preserves the record shape already used by the installed prototype rather than prematurely inventing a complete project/knowledge graph. It stores a stable ID, record kind, title, detail, completion state, and timestamps. The schema is versioned and exported for future migrations.

## Data path

- Compose renders Room Flow streams through QndRepository.
- Create, completion, and delete operations go through repository methods.
- QndDatabase owns the Room database instance.
- LegacyPreferencesMigrator transfers entities and tasks from qnd_local_v1.

## Migration guarantees

1. Migration runs inside one Room transaction.
2. A migration marker is committed in that same transaction.
3. Re-entry after a completed migration is a no-op.
4. Legacy IDs are preserved; insert conflicts are ignored rather than replacing an existing Room row.
5. Malformed JSON or a legacy record without an ID aborts the transaction. The app displays a blocking migration message rather than silently starting with empty data.
6. Legacy SharedPreferences are not deleted, so they remain available as a rollback source.

The timestamp for imported records is the migration time because the legacy record format did not contain timestamps. This is an explicit import timestamp, not the original creation time.

## Verification in this slice

- Repository unit tests cover insertion/normalization, completion/deletion, and kind-scoped observation.
- Pull-request CI runs testDebugUnitTest, assembleDebug, and APK existence/SHA-256 checks.
- Android Room migration instrumentation tests and an actual installed-app upgrade test are not yet included. CI success alone will not establish migration correctness on the user's device.

## Remaining QND 0.2 work

- Add Room migration integration tests, including first launch, repeated launch, malformed legacy JSON, and preservation of both entity/task records.
- Validate upgrade on a device/emulator with pre-existing 0.1.0 data.
- Add project/task/note domain types and explicit relationships after the canonical model is agreed from the archive/spec review.
- Add export/backup/restore with verification tests.
- Separate domain and UI models further and document API contracts only when a server boundary is justified.

## Current boundaries

This slice is not yet a complete QND Foundation. It does not add AI, agents, automation, remote sync, document indexing, project hierarchy, or multi-device APIs. Those capabilities remain governed by QND_MASTER_PLAN.md.
