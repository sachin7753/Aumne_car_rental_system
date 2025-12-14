from fastapi.testclient import TestClient
from sqlalchemy import create_engine, StaticPool
from sqlalchemy.orm import sessionmaker
from ..database import Base, get_db
from ..api_server import app
import pytest

# In-memory database for testing
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_create_car(setup_db):
    response = client.post(
        "/cars/",
        json={"make": "Toyota", "model": "Camry", "year": 2023, "daily_rate": 50.0}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["make"] == "Toyota"
    assert "id" in data

def test_rent_car_success(setup_db):
    # Create Car
    client.post("/cars/", json={"make": "Toyota", "model": "Camry", "year": 2023, "daily_rate": 50.0})
    
    # Rent
    response = client.post(
        "/cars/1/rent",
        json={
            "user_name": "John",
            "start_date": "2023-10-01T10:00:00",
            "end_date": "2023-10-05T10:00:00"
        }
    )
    assert response.status_code == 200

def test_rent_car_overlap_fail(setup_db):
    # Create Car
    client.post("/cars/", json={"make": "Honda", "model": "Civic", "year": 2023, "daily_rate": 50.0})
    
    # Rent 1
    client.post(
        "/cars/1/rent",
        json={
            "user_name": "John",
            "start_date": "2023-10-01T10:00:00",
            "end_date": "2023-10-05T10:00:00"
        }
    )
    
    # Rent 2 (Overlap)
    response = client.post(
        "/cars/1/rent",
        json={
            "user_name": "Jane",
            "start_date": "2023-10-04T10:00:00", 
            "end_date": "2023-10-08T10:00:00"
        }
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Car is not available for the selected dates"

def test_rent_car_non_overlap_success(setup_db):
    # Create Car
    client.post("/cars/", json={"make": "Ford", "model": "Focus", "year": 2023, "daily_rate": 50.0})
    
    # Rent 1
    client.post(
        "/cars/1/rent",
        json={
            "user_name": "John",
            "start_date": "2023-10-01T10:00:00",
            "end_date": "2023-10-05T10:00:00"
        }
    )
    
    # Rent 2 (After)
    response = client.post(
        "/cars/1/rent",
        json={
            "user_name": "Jane",
            "start_date": "2023-10-06T10:00:00", 
            "end_date": "2023-10-08T10:00:00"
        }
    )
    assert response.status_code == 200
