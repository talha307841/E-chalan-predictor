# E-Chalan iOS App

Swift + SwiftUI mobile app for predictive challan zone alerts.

## Tech Stack

- **Language**: Swift 5.9+
- **UI**: SwiftUI
- **Architecture**: MVVM
- **Database**: CoreData (local caching)
- **ML**: CoreML
- **Location**: CoreLocation
- **Maps**: MapKit

## Project Structure

```
ios/
├── EChalan/
│   ├── App/
│   │   ├── EChalanApp.swift
│   │   └── ContentView.swift
│   ├── Views/              # SwiftUI views
│   ├── ViewModels/         # ViewModels
│   ├── Models/             # Data models
│   ├── Services/           # Location, ML, API
│   ├── CoreData/           # CoreData stack
│   └── Resources/          # Assets, Info.plist
├── EChalan.xcodeproj
└── README.md
```

## Setup

### Prerequisites

- Xcode 15.0+
- iOS 16.0+ deployment target
- CocoaPods (for dependencies)

### Build

```bash
xcodebuild -scheme EChalan -configuration Debug
```

### Run

Open `EChalan.xcodeproj` in Xcode and run.

## Features

- **Map View**: Display cameras on map with real-time location
- **Background Tracking**: Continuous location updates when driving
- **Predictive Alerts**: ML-based risk scoring and notifications
- **Offline Support**: Cached camera data and map tiles
- **Battery Optimization**: Adaptive GPS sampling based on activity

## Permissions

- `NSLocationWhenInUseUsageDescription` - For foreground location
- `NSLocationAlwaysAndWhenInUseUsageDescription` - For background location
- `NSUserNotificationsUsageDescription` - For alerts

## Contributing

See [CONTRIBUTING.md](../docs/CONTRIBUTING.md)

