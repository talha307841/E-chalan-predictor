package com.echalan.database

import androidx.room.Database
import androidx.room.RoomDatabase

@Database(
    entities = [CameraEntity::class],
    version = 1,
    exportSchema = false
)
abstract class AppDatabase : RoomDatabase() {
    abstract fun cameraDao(): CameraDao
}

