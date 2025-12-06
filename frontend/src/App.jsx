import { useState, useEffect, useRef } from 'react'
import './App.css'
import CameraMap from './components/CameraMap'
import ChallanList from './components/ChallanList'
import Stats from './components/Stats'

function App() {
    const [cameras, setCameras] = useState([])
    const [challans, setChallans] = useState([])
    const [wsStatus, setWsStatus] = useState('connecting')
    const wsRef = useRef(null)

    // Fetch cameras on mount
    useEffect(() => {
        fetchCameras()
        fetchChallans()
    }, [])

    // WebSocket connection
    useEffect(() => {
        connectWebSocket()

        return () => {
            if (wsRef.current) {
                wsRef.current.close()
            }
        }
    }, [])

    const connectWebSocket = () => {
        const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
        const wsUrl = `${protocol}//${window.location.host}/ws`

        const ws = new WebSocket(wsUrl)

        ws.onopen = () => {
            console.log('WebSocket connected')
            setWsStatus('connected')
        }

        ws.onmessage = (event) => {
            try {
                const message = JSON.parse(event.data)

                if (message.type === 'new_challan') {
                    // Add new challan to the beginning of the list
                    setChallans(prev => [message.data, ...prev])

                    // Play notification sound (optional)
                    // playNotificationSound()
                } else if (message.type === 'new_camera') {
                    setCameras(prev => [...prev, message.data])
                }
            } catch (error) {
                console.error('Error parsing WebSocket message:', error)
            }
        }

        ws.onerror = (error) => {
            console.error('WebSocket error:', error)
            setWsStatus('error')
        }

        ws.onclose = () => {
            console.log('WebSocket disconnected')
            setWsStatus('disconnected')

            // Attempt to reconnect after 3 seconds
            setTimeout(() => {
                connectWebSocket()
            }, 3000)
        }

        wsRef.current = ws
    }

    const fetchCameras = async () => {
        try {
            const response = await fetch('/api/v1/cameras')
            const data = await response.json()
            setCameras(data)
        } catch (error) {
            console.error('Error fetching cameras:', error)
        }
    }

    const fetchChallans = async () => {
        try {
            const response = await fetch('/api/v1/challans?limit=20')
            const data = await response.json()
            setChallans(data)
        } catch (error) {
            console.error('Error fetching challans:', error)
        }
    }

    return (
        <div className="app">
            <header className="app-header">
                <div className="header-content">
                    <h1>
                        <span className="icon">🚦</span>
                        E-Chalan Traffic Monitor
                    </h1>
                    <div className="header-status">
                        <div className={`ws-status ws-status-${wsStatus}`}>
                            <span className="status-dot"></span>
                            {wsStatus === 'connected' && 'Live'}
                            {wsStatus === 'connecting' && 'Connecting...'}
                            {wsStatus === 'disconnected' && 'Disconnected'}
                            {wsStatus === 'error' && 'Error'}
                        </div>
                    </div>
                </div>
            </header>

            <main className="app-main">
                <div className="dashboard-grid">
                    <div className="map-section">
                        <div className="section-header">
                            <h2>Live Camera Map</h2>
                            <span className="camera-count">{cameras.length} cameras</span>
                        </div>
                        <CameraMap cameras={cameras} />
                    </div>

                    <div className="sidebar">
                        <Stats
                            totalCameras={cameras.length}
                            totalChallans={challans.length}
                            activeCameras={cameras.filter(c => c.status === 'active').length}
                        />

                        <div className="section-header">
                            <h2>Recent Challans</h2>
                            {wsStatus === 'connected' && (
                                <span className="live-indicator pulse">● LIVE</span>
                            )}
                        </div>
                        <ChallanList challans={challans} />
                    </div>
                </div>
            </main>
        </div>
    )
}

export default App
