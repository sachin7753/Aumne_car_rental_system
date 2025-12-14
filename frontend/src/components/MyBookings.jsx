import { useState, useEffect } from "react";
import { getMyRentals, cancelRental, getCars } from "../api";
import { Calendar, Trash2 } from "lucide-react";

const MyBookings = () => {
    const [rentals, setRentals] = useState([]);
    const [cars, setCars] = useState({});
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        fetchData();
    }, []);

    const fetchData = async () => {
        try {
            const [rentalsData, carsData] = await Promise.all([
                getMyRentals(),
                getCars()
            ]);

            // Create a map of car details for easy lookup
            const carMap = {};
            carsData.forEach(car => {
                carMap[car.id] = car;
            });

            setRentals(rentalsData);
            setCars(carMap);
        } catch (err) {
            setError("Failed to load bookings.");
        } finally {
            setLoading(false);
        }
    };

    const handleCancel = async (id) => {
        if (window.confirm("Are you sure you want to cancel this booking?")) {
            try {
                await cancelRental(id);
                setRentals(rentals.filter(r => r.id !== id));
            } catch (err) {
                alert("Failed to cancel booking");
            }
        }
    };

    if (loading) return <div style={{ padding: '2rem' }}>Loading bookings...</div>;
    if (error) return <div className="error-message">{error}</div>;

    return (
        <div style={{ paddingBottom: '4rem' }}>
            <header style={{ marginTop: '1rem', marginBottom: '2rem' }}>
                <h1>My Bookings</h1>
            </header>

            {rentals.length === 0 ? (
                <div className="card" style={{ textAlign: 'center', color: '#666' }}>
                    <p>You have no active bookings.</p>
                    <a href="/" className="btn-secondary" style={{ display: 'inline-block', marginTop: '1rem', textDecoration: 'none' }}>
                        Browse Cars
                    </a>
                </div>
            ) : (
                <div className="grid">
                    {rentals.map((rental) => {
                        const car = cars[rental.car_id] || { make: 'Unknown', model: 'Car' };
                        return (
                            <div key={rental.id} className="card">
                                <h2 style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                                    <Calendar size={20} />
                                    {car.make} {car.model}
                                </h2>
                                <div style={{ margin: '1rem 0', color: '#555', fontSize: '0.9rem' }}>
                                    <p><strong>Start:</strong> {new Date(rental.start_date).toLocaleString()}</p>
                                    <p><strong>End:</strong> {new Date(rental.end_date).toLocaleString()}</p>
                                </div>
                                <button
                                    onClick={() => handleCancel(rental.id)}
                                    style={{
                                        backgroundColor: '#ff4d4d',
                                        display: 'flex',
                                        alignItems: 'center',
                                        justifyContent: 'center',
                                        gap: '0.5rem',
                                        width: '100%'
                                    }}
                                >
                                    <Trash2 size={16} /> Cancel Booking
                                </button>
                            </div>
                        );
                    })}
                </div>
            )}
        </div>
    );
};

export default MyBookings;
