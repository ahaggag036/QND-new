package com.qnd.universe.data

import com.qnd.universe.data.local.QndRecordDao
import com.qnd.universe.data.local.QndRecordEntity
import kotlinx.coroutines.flow.Flow
import java.util.UUID

class QndRepository(private val records: QndRecordDao) {
    fun observe(kind: String): Flow<List<QndRecordEntity>> = records.observeByKind(kind)

    suspend fun add(kind: String, title: String, detail: String) {
        val now = System.currentTimeMillis()
        records.upsert(
            QndRecordEntity(
                id = UUID.randomUUID().toString(),
                kind = kind,
                title = title.trim(),
                detail = detail.trim(),
                done = false,
                createdAt = now,
                updatedAt = now
            )
        )
    }

    suspend fun setDone(id: String, done: Boolean) {
        records.setDone(id, done, System.currentTimeMillis())
    }

    suspend fun delete(id: String) {
        records.deleteById(id)
    }
}
