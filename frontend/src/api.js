const API_URL = "http://localhost:8001";

// Helper to get auth header
const getAuthHeaders = () => {
    const token = localStorage.getItem('token');
    return token ? {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    } : { 'Content-Type': 'application/json' };
};

const handleResponse = async (response) => {
    if (response.status === 401) {
        localStorage.removeItem('token');
        window.location.href = '/login';
        throw new Error("Session expired. Please login again.");
    }
    if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || "Request failed");
    }
    return response.json();
};

export const getCars = async () => {
    const response = await fetch(`${API_URL}/cars/`);
    return handleResponse(response);
};

export const getMyRentals = async () => {
    const response = await fetch(`${API_URL}/rentals/my`, {
        headers: getAuthHeaders()
    });
    return handleResponse(response);
};

export const rentCar = async (carId, rentalData) => {
    const response = await fetch(`${API_URL}/cars/${carId}/rent`, {
        method: "POST",
        headers: getAuthHeaders(),
        body: JSON.stringify(rentalData),
    });
    return handleResponse(response);
};

export const cancelRental = async (rentalId) => {
    const response = await fetch(`${API_URL}/rentals/${rentalId}`, {
        method: "DELETE",
        headers: getAuthHeaders()
    });
    return handleResponse(response);
};
