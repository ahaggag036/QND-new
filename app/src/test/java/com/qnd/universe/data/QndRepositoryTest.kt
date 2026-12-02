package com.qnd.universe.data

import com.qnd.universe.data.local.QndRecordDao
import com.qnd.universe.data.local.QndRecordEntity
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class QndRepositoryTest {
    @Test
    fun addStoresTrimmedRecordWithStableIdentityAndKind() = runBlocking {
        val dao = FakeQndRecordDao()
        val repository = QndRepository(dao)

        repository.add("TASK", "  Prepare release  ", "  Verify local storage  ")

        val saved = dao.snapshot.value.single()
        assertTrue(saved.id.isNotBlank())
        assertEquals("TASK", saved.kind)
        assertEquals("Prepare release", saved.title)
        assertEquals("Verify local storage", saved.detail)
        assertFalse(saved.done)
        assertTrue(saved.createdAt > 0L)
        assertEquals(saved.createdAt, saved.updatedAt)
    }

    @Test
    fun completionAndDeletionUpdateOnlyTheTargetRecord() = runBlocking {
        val dao = FakeQndRecordDao()
        val repository = QndRepository(dao)
        repository.add("TASK", "One", "")
        repository.add("TASK", "Two", "")
        val first = dao.snapshot.value.first()

        repository.setDone(first.id, true)
        assertTrue(dao.snapshot.value.first { it.id == first.id }.done)

        repository.delete(first.id)
        assertEquals(listOf("Two"), dao.snapshot.value.map { it.title })
    }

    @Test
    fun observationIsScopedToRecordKind() = runBlocking {
        val dao = FakeQndRecordDao()
        val repository = QndRepository(dao)
        repository.add("ENTITY", "Project", "")
        repository.add("TASK", "Task", "")

        val observed = kotlinx.coroutines.flow.first(repository.observe("ENTITY"))
        assertEquals(listOf("Project"), observed.map { it.title })
    }

    private class FakeQndRecordDao : QndRecordDao {
        val snapshot = MutableStateFlow<List<QndRecordEntity>>(emptyList())

        override fun observeByKind(kind: String): Flow<List<QndRecordEntity>> =
            snapshot.map { records -> records.filter { it.kind == kind } }

        override suspend fun upsert(record: QndRecordEntity) {
            snapshot.value = snapshot.value.filterNot { it.id == record.id } + record
        }

        override suspend fun insertLegacy(records: List<QndRecordEntity>): List<Long> {
            val knownIds = snapshot.value.map { it.id }.toSet()
            val inserted = mutableListOf<Long>()
            records.forEachIndexed { index, record ->
                if (record.id in knownIds) {
                    inserted += -1L
                } else {
                    snapshot.value = snapshot.value + record
                    inserted += (index + 1).toLong()
                }
            }
            return inserted
        }

        override suspend fun setDone(id: String, done: Boolean, updatedAt: Long) {
            snapshot.value = snapshot.value.map {
                if (it.id == id) it.copy(done = done, updatedAt = updatedAt) else it
            }
        }

        override suspend fun deleteById(id: String) {
            snapshot.value = snapshot.value.filterNot { it.id == id }
        }
    }
}
