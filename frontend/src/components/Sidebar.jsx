import { Link, useLocation } from "react-router-dom";
import { Home, LayoutDashboard, LogOut, Gem, CalendarDays, Car } from "lucide-react";

const Sidebar = () => {
    const location = useLocation();

    // Don't show sidebar on login/register pages
    if (['/login', '/register'].includes(location.pathname)) {
        return null;
    }

    const isActive = (path) => location.pathname === path;

    const handleLogout = () => {
        localStorage.removeItem('token');
        window.location.href = '/register';
    };

    return (
        <aside className="sidebar">
            <div className="sidebar-header">
                <div className="logo-container">
                    <Car className="logo-icon" size={32} color="var(--primary-color)" />
                    <span className="logo-text">Car Rental</span>
                </div>
            </div>

            <nav className="sidebar-nav">
                <Link to="/" className={`nav-item ${isActive('/') ? 'active' : ''}`}>
                    <Home />
                    <span>Book Car</span>
                </Link>
                <Link to="/luxury" className={`nav-item ${isActive('/luxury') ? 'active' : ''}`}>
                    <Gem />
                    <span>Luxury</span>
                </Link>
                <Link to="/my-bookings" className={`nav-item ${isActive('/my-bookings') ? 'active' : ''}`}>
                    <CalendarDays />
                    <span>My Bookings</span>
                </Link>
                <Link to="/dashboard" className={`nav-item ${isActive('/dashboard') ? 'active' : ''}`}>
                    <LayoutDashboard />
                    <span>Dashboard</span>
                </Link>
            </nav>

            <div className="sidebar-footer">
                <button
                    onClick={handleLogout}
                    className="nav-item logout-btn"
                >
                    <LogOut />
                    <span>Log Out</span>
                </button>
            </div>
        </aside>
    );
};

export default Sidebar;
