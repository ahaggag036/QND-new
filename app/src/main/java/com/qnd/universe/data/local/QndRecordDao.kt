package com.qnd.universe.data.local

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import kotlinx.coroutines.flow.Flow

@Dao
interface QndRecordDao {
    @Query("SELECT * FROM qnd_records WHERE kind = :kind ORDER BY createdAt DESC, id ASC")
    fun observeByKind(kind: String): Flow<List<QndRecordEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsert(record: QndRecordEntity)

    @Insert(onConflict = OnConflictStrategy.IGNORE)
    suspend fun insertLegacy(records: List<QndRecordEntity>): List<Long>

    @Query("UPDATE qnd_records SET done = :done, updatedAt = :updatedAt WHERE id = :id")
    suspend fun setDone(id: String, done: Boolean, updatedAt: Long)

    @Query("DELETE FROM qnd_records WHERE id = :id")
    suspend fun deleteById(id: String)
}

@Dao
interface QndMigrationDao {
    @Query("SELECT EXISTS(SELECT 1 FROM qnd_migration_state WHERE id = :id)")
    suspend fun isComplete(id: String): Boolean

    @Insert(onConflict = OnConflictStrategy.IGNORE)
    suspend fun markComplete(state: QndMigrationStateEntity)
}
