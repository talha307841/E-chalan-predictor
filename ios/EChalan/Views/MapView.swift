import SwiftUI
import MapKit

struct MapView: View {
    @StateObject private var viewModel = MapViewModel()
    @State private var region = MKCoordinateRegion(
        center: CLLocationCoordinate2D(latitude: 24.8607, longitude: 67.0011),
        span: MKCoordinateSpan(latitudeDelta: 0.1, longitudeDelta: 0.1)
    )
    
    var body: some View {
        Map(coordinateRegion: $region, showsUserLocation: true, annotationItems: viewModel.cameras) { camera in
            MapAnnotation(coordinate: CLLocationCoordinate2D(latitude: camera.lat, longitude: camera.lng)) {
                VStack {
                    Image(systemName: "camera.fill")
                        .foregroundColor(.red)
                    Text(camera.name ?? "Camera")
                        .font(.caption)
                }
            }
        }
        .onAppear {
            viewModel.loadCameras(
                minLat: 24.0,
                maxLat: 25.0,
                minLng: 66.0,
                maxLng: 68.0
            )
        }
    }
}

