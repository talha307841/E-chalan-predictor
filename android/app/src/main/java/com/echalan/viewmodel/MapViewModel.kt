package com.echalan.viewmodel

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.echalan.EChalanApplication
import com.echalan.database.CameraEntity
import com.echalan.repository.CameraRepository
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch

data class MapUiState(
    val cameras: List<CameraEntity> = emptyList(),
    val isLoading: Boolean = false,
    val error: String? = null
)

class MapViewModel(
    application: Application
) : AndroidViewModel(application) {
    
    private val repository: CameraRepository = (application as EChalanApplication).cameraRepository
    
    private val _uiState = MutableStateFlow(MapUiState())
    val uiState: StateFlow<MapUiState> = _uiState.asStateFlow()
    
    init {
        // Observe cameras from database
        viewModelScope.launch {
            repository.getCamerasInBounds(
                minLat = 24.0,
                maxLat = 25.0,
                minLng = 66.0,
                maxLng = 68.0
            ).collect { cameras ->
                _uiState.value = _uiState.value.copy(cameras = cameras)
            }
        }
    }
    
    fun loadCameras(minLat: Double, maxLat: Double, minLng: Double, maxLng: Double) {
        viewModelScope.launch {
            _uiState.value = _uiState.value.copy(isLoading = true, error = null)
            repository.refreshCameras(minLat, maxLat, minLng, maxLng)
            _uiState.value = _uiState.value.copy(isLoading = false)
        }
    }
}

