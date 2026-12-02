package com.qnd.universe.data.local

import android.content.Context
import androidx.room.withTransaction
import org.json.JSONArray
import org.json.JSONException

/**
 * One-time, atomic migration from qnd_local_v1 SharedPreferences.
 * The legacy preferences are deliberately retained after migration as a rollback source.
 */
object LegacyPreferencesMigrator {
    private const val MIGRATION_ID = "shared_preferences_qnd_local_v1"
    private const val PREFS_NAME = "qnd_local_v1"

    suspend fun migrate(context: Context, database: QndDatabase) {
        database.withTransaction {
            if (database.migrations().isComplete(MIGRATION_ID)) return@withTransaction

            val preferences = context.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
            val now = System.currentTimeMillis()
            val legacyRecords = buildList {
                addAll(readRecords(preferences.getString("entities", "[]"), QndRecordKind.ENTITY, now))
                addAll(readRecords(preferences.getString("tasks", "[]"), QndRecordKind.TASK, now))
            }

            val insertedRowIds = database.records().insertLegacy(legacyRecords)
            if (insertedRowIds.any { it == -1L }) {
                throw IllegalStateException(
                    "Legacy QND migration encountered duplicate record IDs; no migration marker was saved."
                )
            }
            database.migrations().markComplete(QndMigrationStateEntity(MIGRATION_ID, now))
        }
    }

    private fun readRecords(raw: String?, kind: String, migratedAt: Long): List<QndRecordEntity> {
        val array = try {
            JSONArray(raw ?: "[]")
        } catch (error: JSONException) {
            throw IllegalStateException(
                "Legacy QND data for $kind is not valid JSON; migration was not marked complete.",
                error
            )
        }

        return buildList {
            for (index in 0 until array.length()) {
                val item = array.optJSONObject(index)
                    ?: throw IllegalStateException("Legacy QND $kind record at index $index is not an object.")
                val id = item.optString("id").trim()
                if (id.isEmpty()) {
                    throw IllegalStateException("Legacy QND $kind record at index $index has no stable id.")
                }
                add(
                    QndRecordEntity(
                        id = id,
                        kind = kind,
                        title = item.optString("title"),
                        detail = item.optString("detail"),
                        done = kind == QndRecordKind.TASK && item.optBoolean("done", false),
                        createdAt = migratedAt,
                        updatedAt = migratedAt
                    )
                )
            }
        }
    }
}
