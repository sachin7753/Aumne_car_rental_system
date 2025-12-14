import { useState, useEffect } from "react";
import { getCars, rentCar } from "../api";

const LuxuryCars = () => {
    const [cars, setCars] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [selectedCar, setSelectedCar] = useState(null);
    const [rentalData, setRentalData] = useState({ user_name: "me", start_date: "", end_date: "" });
    const [modalOpen, setModalOpen] = useState(false);

    useEffect(() => {
        loadCars();
        const interval = setInterval(loadCars, 10000);
        return () => clearInterval(interval);
    }, []);

    const loadCars = async () => {
        try {
            const data = await getCars();
            // Filter for Luxury cars
            const luxury = data.filter(car => car.category === 'Luxury');
            setCars(luxury);
        } catch (err) {
            setError("Failed to load cars.");
        } finally {
            setLoading(false);
        }
    };

    const handleRentClick = (car) => {
        setSelectedCar(car);
        setModalOpen(true);
    };

    const handleRentalSubmit = async (e) => {
        e.preventDefault();
        try {
            await rentCar(selectedCar.id, rentalData);
            alert("Car rented successfully!");
            setModalOpen(false);
            loadCars();
        } catch (err) {
            alert(err.message);
        }
    };

    return (
        <main>
            <header style={{ marginTop: '1rem', marginBottom: '2rem' }}>
                <h1 style={{ fontSize: '2.5em', fontWeight: '800', letterSpacing: '-1px', color: '#D4AF37' }}>Luxury Collection</h1>
                <p style={{ color: '#888' }}>Experience the extraordinary.</p>
            </header>

            {loading && <p>Loading luxury fleet...</p>}
            {error && <p style={{ color: "red" }}>{error}</p>}

            <div className="grid">
                {cars.map((car) => (
                    <div key={car.id} className="card" style={{ borderColor: '#D4AF37' }}>
                        <div className="car-image-container">
                            <img
                                src={car.image_url || "https://images.unsplash.com/photo-1568605117036-5fe5e7bab0b7?auto=format&fit=crop&q=80&w=1000"}
                                alt={`${car.make} ${car.model}`}
                                className="car-image"
                            />
                        </div>
                        <h2 style={{ color: '#D4AF37' }}>{car.make} {car.model}</h2>
                        <div className="car-info-row">
                            <span className="car-year">{car.year}</span>
                            <span className="car-mileage">{car.mileage ? `${car.mileage} kmpl` : 'N/A'}</span>
                        </div>
                        <p style={{ fontSize: '1.2em' }}>Price: ₹{car.daily_rate}/day</p>
                        <p style={{ color: car.available ? "green" : "red", fontWeight: "bold" }}>
                            {car.available ? "Available" : "Rented"}
                        </p>
                        <button
                            disabled={!car.available}
                            onClick={() => handleRentClick(car)}
                            style={{ backgroundColor: '#D4AF37' }}
                        >
                            {car.available ? "Reserve Now" : "Unavailable"}
                        </button>
                    </div>
                ))}
            </div>

            {modalOpen && (
                <div className="modal-overlay">
                    <div className="modal">
                        <h2>Reserve {selectedCar.make} {selectedCar.model}</h2>
                        <form onSubmit={handleRentalSubmit}>
                            <div className="form-group">
                                <label>Start Date:</label>
                                <input
                                    type="datetime-local"
                                    required
                                    value={rentalData.start_date}
                                    onChange={(e) => setRentalData({ ...rentalData, start_date: e.target.value })}
                                />
                            </div>
                            <div className="form-group">
                                <label>End Date:</label>
                                <input
                                    type="datetime-local"
                                    required
                                    value={rentalData.end_date}
                                    onChange={(e) => setRentalData({ ...rentalData, end_date: e.target.value })}
                                />
                            </div>
                            <div className="modal-actions">
                                <button type="button" className="btn-secondary" onClick={() => setModalOpen(false)}>Cancel</button>
                                <button type="submit" style={{ backgroundColor: '#D4AF37' }}>Confirm Reservation</button>
                            </div>
                        </form>
                    </div>
                </div>
            )}
        </main>
    );
};

export default LuxuryCars;
