# QND 0.2 — Repository Audit (Initial Baseline)

**Audit date:** 2026-12-02  
**Repository:** https://github.com/ahaggag036/QND-new  
**Branch audited:** `main`  
**Audited commit:** `7f5b607326a261d780ca31f93e5be03ab8f2d0a9`  
**Audit status:** Partial — repository inspected; uploaded archives not yet available to the execution environment.

> This is an evidence record, not an architecture approval. No Foundation rewrite or persistence technology decision is authorized by this audit alone.

## 1. Repository and access

- Default branch: `main`.
- Repository visibility observed through GitHub: **public**.
- A separate repository, `ahaggag036/QND`, is private but currently empty (GitHub Git tree endpoint returned HTTP 409: repository is empty).
- Current `QND-new/main` head: `7f5b607326a261d780ca31f93e5be03ab8f2d0a9`.
- Only one branch was returned by branch search at audit time: `main`.

**Security consequence:** Do not place credentials, tokens, private configuration, or owner-only material in `QND-new` while it remains public. Review visibility and repository contents before any sensitive material is handled.

## 2. Complete tracked tree observed

The recursive Git tree response was not truncated and contained 18 entries (including directories):

```text
.github/
  workflows/
    actions-smoke.yml
    qnd-android-build.yml
QND_ANDROID_MILESTONE.md
QND_MASTER_PLAN.md
README.md
app/
  build.gradle.kts
  src/
    main/
      AndroidManifest.xml
      java/com/qnd/universe/MainActivity.kt
build.gradle.kts
gradle.properties
settings.gradle.kts
```

No tracked Gradle wrapper, version catalog, test source set, backend source, Python package, database schema, migration, or Room implementation was present in this tree.

## 3. Android implementation — verified

- Kotlin + Jetpack Compose.
- Application ID: `com.qnd.universe`.
- `minSdk = 26`, `targetSdk = 35`, `compileSdk = 35`.
- Android Gradle Plugin: `8.7.3`.
- Kotlin: `2.0.21`.
- Java and Kotlin JVM targets: `17`.
- Compose BOM: `2024.12.01`; Activity Compose: `1.10.0`.
- App dependencies currently contain Compose UI/Material3/tooling and extended icons; no Room or other persistence library is declared.
- `MainActivity.kt` contains the data class, persistence functions, UI state, and Compose UI in one source file.
- Entities and tasks are serialized as JSON arrays in `SharedPreferences` under `qnd_local_v1`.
- Supported operations in the inspected screen: create/delete entities, create/delete tasks, toggle task completion.
- No independent domain, application, repository, or data modules were found in the tracked tree.
- Manifest sets `allowBackup="true"`; no network permission is declared.

The code's JSON read path catches an exception around array construction but then assumes each array member is a valid JSON object. Malformed individual records can therefore still fail during record mapping. This is a code-level risk to cover in persistence/migration tests, not evidence that user data is currently corrupted.

## 4. Build and CI — verified

Two workflows are tracked:

- `.github/workflows/qnd-android-build.yml`: checks out source, sets up JDK 17, locates/installs Android SDK packages, downloads Gradle 8.9, runs `clean assembleDebug`, checks the APK exists, and uploads it as an artifact.
- `.github/workflows/actions-smoke.yml`: runner smoke check only.

The Android build workflow does **not** currently run unit tests, instrumentation tests, lint, migration tests, or dependency verification. It downloads Gradle 8.9 at runtime; no Gradle wrapper is tracked.

Recent Actions history inspected:
- Run `46796213107`: `QND Android Build`, completed/success, commit `995b115b505b46db41cfb5f71d028d2d5e090802`.
- Run `46796214554`: superseded `QND Android APK`, completed/startup_failure.
- Several neighboring attempts had failure or startup_failure outcomes. Do not characterize the entire run history as successful.

## 5. Documentation cross-check

`QND_ANDROID_MILESTONE.md` describes the Android slice as not being a full port of a Python/SQLite owner console. However, the current `QND-new` tracked tree contains no Python/SQLite owner-console source. This is a key reason the owner archive must be inspected before selecting an implementation boundary.

`QND_MASTER_PLAN.md` remains the project charter. Its target architecture and roadmap are proposals unless explicitly identified as verified current state.

## 6. Uploaded archive inspection — blocked, not assumed

The conversation records these uploaded files:

- `qnd_foundation_prototype_0.1.2.zip`
- `QND_OWNER_ACCESS_0.1.3.zip`
- `SHA256SUMS_QND_OWNER_ACCESS_0.1.3.txt`
- `QND_OWNER_CREDENTIALS_0.1.3.txt`

At audit time, these exact files were not present in the active execution filesystem (`/mnt/data` contained no uploaded archive; the file-search index returned no matching content). Consequently:

- ZIP integrity has **not** been tested.
- The supplied SHA-256 manifest has **not** been checked against the ZIP.
- Archive contents, source code, schemas, tests, and dependency manifests remain **unknown**.
- Credential-file contents were not opened, printed, copied, or committed.

No claim is made that the packages are corrupt, empty, or incompatible. Their contents remain uninspected.

## 7. Initial gap register

| Area | Observed state | Consequence |
|---|---|---|
| Persistence | JSON in SharedPreferences | Need a lossless migration and corruption-safe import path |
| Domain model | Private data class in MainActivity | Domain rules and identifiers are not yet reusable across clients |
| Database | No Room/SQLite dependency in repository | Do not add a database until archive reuse and schema are assessed |
| Backend | None in tracked tree | API/server boundary remains undecided |
| Tests | No tracked tests or test dependencies | CI currently proves APK assembly, not product correctness |
| Build reproducibility | No Gradle wrapper; CI downloads Gradle 8.9 | Pin and verify build tooling as part of hardening |
| Secrets | Repository is public | Keep all credentials outside this repository |
| Legacy owner system | Mentioned in milestone doc, absent from tree | Owner archive inspection is a gating input |

## 8. Next required work

1. Make the four uploaded files available to the execution environment or provide an accessible private file reference.
2. Verify the checksum manifest against the exact owner ZIP; test both ZIP archives before extraction.
3. Extract into isolated, non-public workspace directories; inventory paths and dependency manifests.
4. Inspect source, schema, migrations, tests, deployment assumptions, and credential *structure* without exposing secret values.
5. Compare reusable owner/Foundation capabilities against the Android prototype.
6. Only then write an Architecture Decision Record for local persistence, backend/API boundary, and migration plan.
7. Implement the first QND 0.2 slice with tests and CI.

**No implementation technology decision is made in this audit.**
