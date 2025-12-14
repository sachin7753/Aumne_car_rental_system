import React, { useEffect, useState } from 'react';
import { getCars } from '../api';

const CarList = ({ onRent }) => {
    const [cars, setCars] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        fetchCars();
    }, []);

    const fetchCars = async () => {
        try {
            const data = await getCars();
            setCars(data);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    if (loading) return <div>Loading cars...</div>;
    if (error) return <div style={{ color: 'red' }}>Error: {error}</div>;

    return (
        <div className="car-list">
            <h2>Available Cars</h2>
            <div className="grid">
                {cars.map(car => (
                    <div key={car.id} className="card">
                        <h3>{car.make} {car.model} ({car.year})</h3>
                        <p>Rate: ${car.daily_rate}/day</p>
                        <p>Status: {car.available ? "Available" : "Rented"}</p>
                        {car.available && (
                            <button onClick={() => onRent(car)}>Rent Now</button>
                        )}
                    </div>
                ))}
            </div>
        </div>
    );
};

export default CarList;
