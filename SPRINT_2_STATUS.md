# Sprint 2: Mobile Basic - Implementation Status

## ✅ Completed

### Android
- [x] **Map View**: Google Maps Compose integration with camera markers
- [x] **Room Database**: CameraEntity, CameraDao, AppDatabase setup
- [x] **API Integration**: Retrofit service for fetching cameras from backend
- [x] **Repository Pattern**: CameraRepository for data management
- [x] **ViewModel**: MapViewModel with state management
- [x] **Location Service**: Background location tracking service skeleton

### iOS
- [x] **Map View**: MapKit integration with camera annotations
- [x] **API Service**: URLSession-based API client
- [x] **ViewModels**: MapViewModel with Combine
- [x] **Models**: CameraModel and API response models
- [x] **Location Manager**: CoreLocation integration (from skeleton)

## 🚧 Remaining Tasks

### Android
- [ ] Add Google Maps API key configuration
- [ ] Implement proper dependency injection (Hilt/Koin)
- [ ] Add location permission handling UI
- [ ] Complete location service implementation
- [ ] Add map bounds change listener to refresh cameras
- [ ] Implement offline caching strategy

### iOS
- [ ] Add CoreData setup for camera caching
- [ ] Implement proper error handling
- [ ] Add loading states UI
- [ ] Complete location tracking implementation
- [ ] Add map region change handling

## 📝 Notes

- **API Base URL**: Currently hardcoded to `http://127.0.0.1:8000/api/v1/`
  - For production, move to configuration file
  - For Android emulator, use `10.0.2.2` instead of `127.0.0.1`
  
- **Google Maps**: Requires API key in AndroidManifest.xml
  - Get key from: https://console.cloud.google.com/
  - Enable Maps SDK for Android
  
- **Testing**: 
  - Android: Test on emulator or device with backend running
  - iOS: Test on simulator or device
  - Both require backend to be running on accessible network

## Next Steps (Sprint 3)

1. Implement geofence logic for rule-based alerts
2. Add notification engine
3. Implement configurable thresholds
4. Add user settings screen

