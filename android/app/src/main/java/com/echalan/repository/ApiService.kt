package com.echalan.repository

import retrofit2.http.GET
import retrofit2.http.Query

interface ApiService {
    @GET("cameras")
    suspend fun getCameras(
        @Query("bbox") bbox: String
    ): CameraResponse
}

data class CameraResponse(
    val type: String,
    val features: List<CameraFeature>
)

data class CameraFeature(
    val type: String,
    val geometry: CameraGeometry,
    val properties: CameraProperties
)

data class CameraGeometry(
    val type: String,
    val coordinates: List<Double>
)

data class CameraProperties(
    val id: String,
    val name: String?,
    val type: String,
    val lat: Double,
    val lng: Double,
    val radius_m: Int,
    val speed_limit_kmph: Int?,
    val enforcement_hours: String?,
    val source: String,
    val confidence: Float,
    val last_verified: String?,
    val created_at: String,
    val updated_at: String
)

