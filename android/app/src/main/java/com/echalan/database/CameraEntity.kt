package com.echalan.database

import androidx.room.Entity
import androidx.room.PrimaryKey
import java.util.UUID

@Entity(tableName = "cameras")
data class CameraEntity(
    @PrimaryKey
    val id: String,
    val name: String?,
    val type: String,
    val lat: Double,
    val lng: Double,
    val radiusM: Int,
    val speedLimitKmph: Int?,
    val enforcementHours: String?,
    val source: String,
    val confidence: Float,
    val lastVerified: Long?,
    val createdAt: Long,
    val updatedAt: Long
)

