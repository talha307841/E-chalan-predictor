import './Stats.css'

function Stats({ totalCameras, totalChallans, activeCameras }) {
    const stats = [
        {
            icon: '📹',
            label: 'Total Cameras',
            value: totalCameras,
            color: 'accent'
        },
        {
            icon: '✅',
            label: 'Active Cameras',
            value: activeCameras,
            color: 'success'
        },
        {
            icon: '📋',
            label: 'Total Challans',
            value: totalChallans,
            color: 'warning'
        }
    ]

    return (
        <div className="stats-grid">
            {stats.map((stat, index) => (
                <div key={index} className="stat-card card">
                    <div className="stat-icon" style={{ background: `var(--${stat.color})` }}>
                        {stat.icon}
                    </div>
                    <div className="stat-content">
                        <div className="stat-label">{stat.label}</div>
                        <div className="stat-value">{stat.value}</div>
                    </div>
                </div>
            ))}
        </div>
    )
}

export default Stats
