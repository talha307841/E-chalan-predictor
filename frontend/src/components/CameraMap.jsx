import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet'
import 'leaflet/dist/leaflet.css'
import './CameraMap.css'

// Fix for default marker icons in React-Leaflet
import L from 'leaflet'
import markerIcon from 'leaflet/dist/images/marker-icon.png'
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png'
import markerShadow from 'leaflet/dist/images/marker-shadow.png'

delete L.Icon.Default.prototype._getIconUrl
L.Icon.Default.mergeOptions({
    iconRetinaUrl: markerIcon2x,
    iconUrl: markerIcon,
    shadowUrl: markerShadow,
})

function CameraMap({ cameras }) {
    // Default center: Karachi
    const center = [24.8607, 67.0011]

    const getCameraIcon = (type) => {
        const colors = {
            'speed_cam': '#3b82f6',
            'red_light': '#ef4444',
            'surveillance': '#10b981'
        }

        return L.divIcon({
            className: 'custom-marker',
            html: `<div class="marker-pin" style="background-color: ${colors[type] || '#3b82f6'}">
               <div class="marker-pulse"></div>
             </div>`,
            iconSize: [30, 30],
            iconAnchor: [15, 30],
        })
    }

    return (
        <div className="map-container card">
            <MapContainer
                center={center}
                zoom={12}
                style={{ height: '100%', width: '100%', borderRadius: '8px' }}
            >
                <TileLayer
                    attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
                    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                />

                {cameras.map((camera) => (
                    <Marker
                        key={camera.id}
                        position={[camera.lat, camera.lng]}
                        icon={getCameraIcon(camera.type)}
                    >
                        <Popup>
                            <div className="camera-popup">
                                <h3>Camera #{camera.id}</h3>
                                <div className="popup-details">
                                    <div className="detail-row">
                                        <span className="label">Type:</span>
                                        <span className="value">{camera.type.replace('_', ' ')}</span>
                                    </div>
                                    <div className="detail-row">
                                        <span className="label">Status:</span>
                                        <span className={`badge badge-${camera.status === 'active' ? 'success' : 'warning'}`}>
                                            {camera.status}
                                        </span>
                                    </div>
                                    <div className="detail-row">
                                        <span className="label">Location:</span>
                                        <span className="value">
                                            {camera.lat.toFixed(4)}, {camera.lng.toFixed(4)}
                                        </span>
                                    </div>
                                </div>
                            </div>
                        </Popup>
                    </Marker>
                ))}
            </MapContainer>
        </div>
    )
}

export default CameraMap
