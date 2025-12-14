import { useEffect, useState } from 'react';

const Dashboard = () => {
    const [stats, setStats] = useState(null);

    useEffect(() => {
        const fetchStats = () => {
            fetch('http://localhost:8001/stats/')
                .then(res => res.json())
                .then(data => setStats(data))
                .catch(err => console.error(err));
        };

        fetchStats();
        const interval = setInterval(fetchStats, 10000);
        return () => clearInterval(interval);
    }, []);

    if (!stats) return <div>Loading dashboard...</div>;

    return (
        <div>
            <h1>Dashboard</h1>
            <div className="grid">
                <div className="card">
                    <h2>Total Cars</h2>
                    <p style={{ fontSize: '2em', fontWeight: 'bold' }}>{stats.total_cars}</p>
                </div>
                <div className="card">
                    <h2>Available</h2>
                    <p style={{ fontSize: '2em', fontWeight: 'bold', color: 'green' }}>{stats.available_cars}</p>
                </div>
                <div className="card">
                    <h2>Booked</h2>
                    <p style={{ fontSize: '2em', fontWeight: 'bold', color: 'red' }}>{stats.booked_cars}</p>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
