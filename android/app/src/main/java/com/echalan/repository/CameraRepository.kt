package com.echalan.repository

import com.echalan.database.CameraDao
import com.echalan.database.CameraEntity
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

class CameraRepository(
    private val apiService: ApiService,
    private val cameraDao: CameraDao,
    private val baseUrl: String = "http://127.0.0.1:8000/api/v1/"
) {
    fun getCamerasInBounds(minLat: Double, maxLat: Double, minLng: Double, maxLng: Double): Flow<List<CameraEntity>> {
        return cameraDao.getCamerasInBounds(minLat, maxLat, minLng, maxLng)
    }
    
    suspend fun refreshCameras(minLat: Double, maxLat: Double, minLng: Double, maxLng: Double) {
        try {
            val bbox = "$minLat,$minLng,$maxLat,$maxLng"
            val response = apiService.getCameras(bbox)
            
            val entities = response.features.map { feature ->
                CameraEntity(
                    id = feature.properties.id,
                    name = feature.properties.name,
                    type = feature.properties.type,
                    lat = feature.properties.lat,
                    lng = feature.properties.lng,
                    radiusM = feature.properties.radius_m,
                    speedLimitKmph = feature.properties.speed_limit_kmph,
                    enforcementHours = feature.properties.enforcement_hours,
                    source = feature.properties.source,
                    confidence = feature.properties.confidence,
                    lastVerified = feature.properties.last_verified?.let { 
                        java.time.Instant.parse(it).toEpochMilli() 
                    },
                    createdAt = java.time.Instant.parse(feature.properties.created_at).toEpochMilli(),
                    updatedAt = java.time.Instant.parse(feature.properties.updated_at).toEpochMilli()
                )
            }
            
            cameraDao.insertCameras(entities)
        } catch (e: Exception) {
            // Log error, use cached data
            e.printStackTrace()
        }
    }
}

