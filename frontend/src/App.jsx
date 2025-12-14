import { useState, useEffect } from "react";
import { BrowserRouter as Router, Routes, Route, Link, useLocation, Navigate } from "react-router-dom";
import { getCars, rentCar } from "./api";
import Login from "./components/Login";
import Register from "./components/Register";
import Dashboard from "./components/Dashboard";
import LuxuryCars from "./components/LuxuryCars";
import MyBookings from "./components/MyBookings";
import Sidebar from "./components/Sidebar";
import "./App.css";

// Protected Route Component
const ProtectedRoute = ({ children }) => {
  const token = localStorage.getItem('token');
  if (!token) {
    return <Navigate to="/register" replace />;
  }
  return children;
};

// Main Content Component (Child of Router)
const MainContent = () => {
  const [cars, setCars] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedCar, setSelectedCar] = useState(null);
  const [rentalData, setRentalData] = useState({ user_name: "me", start_date: "", end_date: "" });
  const [modalOpen, setModalOpen] = useState(false);

  const location = useLocation();

  useEffect(() => {
    loadCars();

    // Auto-refresh every 10 seconds
    const interval = setInterval(() => {
      loadCars();
    }, 10000);

    return () => clearInterval(interval);
  }, [location.pathname]);

  const loadCars = async () => {
    try {
      const data = await getCars();
      const standard = data.filter(car => car.category === 'Standard');
      setCars(standard);
    } catch (err) {
      setError("Failed to load cars. Is the backend running?");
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

  // Determine if we should show the sidebar
  const showSidebar = !['/login', '/register'].includes(location.pathname);

  return (
    <div className={`App ${showSidebar ? 'app-layout' : ''}`}>
      {showSidebar && <Sidebar />}

      <div className={showSidebar ? "main-content" : ""}>
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />

          <Route path="/dashboard" element={
            <ProtectedRoute>
              <Dashboard />
            </ProtectedRoute>
          } />

          <Route path="/luxury" element={
            <ProtectedRoute>
              <LuxuryCars />
            </ProtectedRoute>
          } />

          <Route path="/my-bookings" element={
            <ProtectedRoute>
              <MyBookings />
            </ProtectedRoute>
          } />

          <Route path="/" element={
            <ProtectedRoute>
              <header style={{ marginTop: '1rem', marginBottom: '2rem' }}>
                <h1 style={{ fontSize: '2.5em', fontWeight: '800', letterSpacing: '-1px' }}>Car Rental System</h1>
              </header>
              <main>
                {loading && <p>Loading cars...</p>}
                {error && <p style={{ color: "red" }}>{error}</p>}

                <div className="grid">
                  {cars.map((car) => (
                    <div key={car.id} className="card">
                      <div className="car-image-container">
                        <img
                          src={car.image_url || "https://images.unsplash.com/photo-1568605117036-5fe5e7bab0b7?auto=format&fit=crop&q=80&w=1000"}
                          alt={`${car.make} ${car.model}`}
                          className="car-image"
                        />
                      </div>
                      <div className="car-details">
                        <h2>{car.make} {car.model}</h2>
                        <div className="car-info-row">
                          <span className="car-year">{car.year}</span>
                          <span className="car-mileage">{car.mileage ? `${car.mileage} kmpl` : 'N/A'}</span>
                        </div>
                        <p className="car-price">₹{car.daily_rate}/day</p>
                        <p style={{ color: car.available ? "green" : "red", fontWeight: "bold" }}>
                          {car.available ? "Available" : "Rented"}
                        </p>
                      </div>
                      <button
                        disabled={!car.available}
                        onClick={() => handleRentClick(car)}
                      >
                        {car.available ? "Rent Now" : "Unavailable"}
                      </button>
                    </div>
                  ))}
                </div>

                {modalOpen && (
                  <div className="modal-overlay">
                    <div className="modal">
                      <h2>Rent {selectedCar.make} {selectedCar.model}</h2>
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
                          <button type="submit">Confirm Rental</button>
                        </div>
                      </form>
                    </div>
                  </div>
                )}
              </main>
            </ProtectedRoute>
          } />
        </Routes>
      </div>
    </div>
  );
};

function App() {
  return (
    <Router>
      <MainContent />
    </Router>
  );
}

export default App;
