package com.qnd.universe.data.local

import android.content.Context
import androidx.room.Database
import androidx.room.Room
import androidx.room.RoomDatabase

@Database(
    entities = [QndRecordEntity::class, QndMigrationStateEntity::class],
    version = 1,
    exportSchema = true
)
abstract class QndDatabase : RoomDatabase() {
    abstract fun records(): QndRecordDao
    abstract fun migrations(): QndMigrationDao

    companion object {
        @Volatile private var INSTANCE: QndDatabase? = null

        fun getInstance(context: Context): QndDatabase =
            INSTANCE ?: synchronized(this) {
                INSTANCE ?: Room.databaseBuilder(
                    context.applicationContext,
                    QndDatabase::class.java,
                    "qnd_foundation.db"
                ).build().also { INSTANCE = it }
            }
    }
}
