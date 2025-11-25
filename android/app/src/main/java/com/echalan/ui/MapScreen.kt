package com.echalan.ui

import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.lifecycle.viewmodel.compose.viewModel
import com.echalan.viewmodel.MapViewModel
import com.google.android.gms.maps.model.CameraPosition
import com.google.android.gms.maps.model.LatLng
import com.google.maps.android.compose.GoogleMap
import com.google.maps.android.compose.Marker
import com.google.maps.android.compose.MarkerState
import com.google.maps.android.compose.rememberCameraPositionState

@Composable
fun MapScreen(
    viewModel: MapViewModel = viewModel()
) {
    val karachi = LatLng(24.8607, 67.0011)
    val cameraPositionState = rememberCameraPositionState {
        position = CameraPosition.fromLatLngZoom(karachi, 12f)
    }
    
    val uiState by viewModel.uiState.collectAsState()
    
    GoogleMap(
        modifier = Modifier.fillMaxSize(),
        cameraPositionState = cameraPositionState,
        onMapLoaded = {
            // Load cameras when map is ready
            viewModel.loadCameras(
                minLat = 24.0,
                maxLat = 25.0,
                minLng = 66.0,
                maxLng = 68.0
            )
        }
    ) {
        // Display camera markers
        uiState.cameras.forEach { camera ->
            Marker(
                state = MarkerState(position = LatLng(camera.lat, camera.lng)),
                title = camera.name ?: "Camera",
                snippet = "Type: ${camera.type}, Speed: ${camera.speedLimitKmph} km/h"
            )
        }
    }
}

