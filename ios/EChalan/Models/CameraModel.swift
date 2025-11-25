import Foundation

struct CameraModel: Identifiable {
    let id: String
    let name: String?
    let type: String
    let lat: Double
    let lng: Double
    let radiusM: Int
    let speedLimitKmph: Int?
    let source: String
    let confidence: Float
}

struct CameraResponse: Codable {
    let type: String
    let features: [CameraFeature]
}

struct CameraFeature: Codable {
    let type: String
    let geometry: CameraGeometry
    let properties: CameraProperties
}

struct CameraGeometry: Codable {
    let type: String
    let coordinates: [Double]
}

struct CameraProperties: Codable {
    let id: String
    let name: String?
    let type: String
    let lat: Double
    let lng: Double
    let radius_m: Int
    let speed_limit_kmph: Int?
    let enforcement_hours: String?
    let source: String
    let confidence: Float
    let last_verified: String?
    let created_at: String
    let updated_at: String
}

