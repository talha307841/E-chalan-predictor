import './ChallanList.css'

function ChallanList({ challans }) {
    const formatTime = (timestamp) => {
        if (!timestamp) return 'Just now'

        const date = new Date(timestamp)
        const now = new Date()
        const diff = Math.floor((now - date) / 1000) // seconds

        if (diff < 60) return 'Just now'
        if (diff < 3600) return `${Math.floor(diff / 60)}m ago`
        if (diff < 86400) return `${Math.floor(diff / 3600)}h ago`
        return date.toLocaleDateString()
    }

    return (
        <div className="challan-list card">
            {challans.length === 0 ? (
                <div className="empty-state">
                    <span className="empty-icon">📋</span>
                    <p>No challans yet</p>
                    <small>Challans will appear here in real-time</small>
                </div>
            ) : (
                <div className="challan-items">
                    {challans.map((challan, index) => (
                        <div key={challan.id} className="challan-item fade-in" style={{ animationDelay: `${index * 0.05}s` }}>
                            <div className="challan-header">
                                <div className="vehicle-number">
                                    {challan.vehicle_number}
                                </div>
                                <div className="challan-time">
                                    {formatTime(challan.timestamp)}
                                </div>
                            </div>
                            <div className="challan-details">
                                <div className="detail-item">
                                    <span className="detail-icon">📍</span>
                                    <span className="detail-text">
                                        {challan.lat.toFixed(4)}, {challan.lng.toFixed(4)}
                                    </span>
                                </div>
                                {challan.violation_type && (
                                    <div className="detail-item">
                                        <span className="detail-icon">⚠️</span>
                                        <span className="detail-text">{challan.violation_type}</span>
                                    </div>
                                )}
                                {challan.fine_amount && (
                                    <div className="detail-item">
                                        <span className="detail-icon">💰</span>
                                        <span className="detail-text">PKR {challan.fine_amount}</span>
                                    </div>
                                )}
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    )
}

export default ChallanList
