package com.echalan.ui

import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import com.echalan.ui.theme.EChalanTheme

@Composable
fun EChalanApp() {
    EChalanTheme {
        Surface(
            modifier = Modifier.fillMaxSize(),
            color = MaterialTheme.colorScheme.background
        ) {
            MapScreen()
        }
    }
}

@Composable
fun MapScreen() {
    // TODO: Implement map view with camera overlays
    // Placeholder for now
}

