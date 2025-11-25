import Foundation
import Combine

class MapViewModel: ObservableObject {
    @Published var cameras: [CameraModel] = []
    @Published var isLoading = false
    @Published var error: String?
    
    private let apiService = ApiService()
    
    func loadCameras(minLat: Double, maxLat: Double, minLng: Double, maxLng: Double) {
        isLoading = true
        error = nil
        
        let bbox = "\(minLat),\(minLng),\(maxLat),\(maxLng)"
        
        apiService.fetchCameras(bbox: bbox) { [weak self] result in
            DispatchQueue.main.async {
                self?.isLoading = false
                switch result {
                case .success(let response):
                    self?.cameras = response.features.map { feature in
                        CameraModel(
                            id: feature.properties.id,
                            name: feature.properties.name,
                            type: feature.properties.type,
                            lat: feature.properties.lat,
                            lng: feature.properties.lng,
                            radiusM: feature.properties.radius_m,
                            speedLimitKmph: feature.properties.speed_limit_kmph,
                            source: feature.properties.source,
                            confidence: feature.properties.confidence
                        )
                    }
                case .failure(let error):
                    self?.error = error.localizedDescription
                }
            }
        }
    }
}

