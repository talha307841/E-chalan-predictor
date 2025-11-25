package com.echalan.database

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import kotlinx.coroutines.flow.Flow

@Dao
interface CameraDao {
    @Query("SELECT * FROM cameras WHERE lat BETWEEN :minLat AND :maxLat AND lng BETWEEN :minLng AND :maxLng")
    fun getCamerasInBounds(minLat: Double, maxLat: Double, minLng: Double, maxLng: Double): Flow<List<CameraEntity>>
    
    @Query("SELECT * FROM cameras")
    fun getAllCameras(): Flow<List<CameraEntity>>
    
    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertCameras(cameras: List<CameraEntity>)
    
    @Query("DELETE FROM cameras")
    suspend fun deleteAll()
}

