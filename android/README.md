# E-Chalan Android App

Kotlin + Jetpack Compose mobile app for predictive challan zone alerts.

## Tech Stack

- **Language**: Kotlin
- **UI**: Jetpack Compose
- **Architecture**: MVVM with Clean Architecture
- **Database**: Room (local caching)
- **ML**: TensorFlow Lite
- **Location**: FusedLocationProvider
- **Maps**: Google Maps / Mapbox

## Project Structure

```
android/
├── app/
│   ├── src/
│   │   ├── main/
│   │   │   ├── java/com/echalan/
│   │   │   │   ├── ui/              # Compose screens
│   │   │   │   ├── viewmodel/       # ViewModels
│   │   │   │   ├── repository/      # Data layer
│   │   │   │   ├── database/        # Room entities, DAOs
│   │   │   │   ├── service/         # Background services
│   │   │   │   ├── ml/              # TFLite inference
│   │   │   │   └── utils/           # Utilities
│   │   │   └── res/                 # Resources
│   │   └── test/                    # Unit tests
│   └── build.gradle.kts
├── build.gradle.kts
└── settings.gradle.kts
```

## Setup

### Prerequisites

- Android Studio Hedgehog (2023.1.1) or later
- JDK 17+
- Android SDK 34+

### Build

```bash
./gradlew build
```

### Run

```bash
./gradlew installDebug
```

## Features

- **Map View**: Display cameras on map with real-time location
- **Background Tracking**: Continuous location updates when driving
- **Predictive Alerts**: ML-based risk scoring and notifications
- **Offline Support**: Cached camera data and map tiles
- **Battery Optimization**: Adaptive GPS sampling based on activity

## Permissions

- `ACCESS_FINE_LOCATION` - Required for GPS tracking
- `ACCESS_BACKGROUND_LOCATION` - For background updates
- `POST_NOTIFICATIONS` - For alerts

## Contributing

See [CONTRIBUTING.md](../docs/CONTRIBUTING.md)

