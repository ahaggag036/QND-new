package com.qnd.universe.data.local

import androidx.room.Entity
import androidx.room.Index
import androidx.room.PrimaryKey

@Entity(
    tableName = "qnd_records",
    indices = [Index("kind"), Index("updatedAt")]
)
data class QndRecordEntity(
    @PrimaryKey val id: String,
    val kind: String,
    val title: String,
    val detail: String,
    val done: Boolean,
    val createdAt: Long,
    val updatedAt: Long
)

@Entity(tableName = "qnd_migration_state")
data class QndMigrationStateEntity(
    @PrimaryKey val id: String,
    val completedAt: Long
)

object QndRecordKind {
    const val ENTITY = "ENTITY"
    const val TASK = "TASK"
}
