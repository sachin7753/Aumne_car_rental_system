import urllib.request
import json
import time
from datetime import datetime

BASE_URL = "http://localhost:8001"

def make_request(method, url, data=None):
    try:
        req = urllib.request.Request(url, method=method)
        req.add_header('Content-Type', 'application/json')
        if data:
            json_data = json.dumps(data).encode('utf-8')
            req.data = json_data
        
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8'), response.getcode()
    except urllib.error.HTTPError as e:
        return e.read().decode('utf-8'), e.code
    except Exception as e:
        print(f"Request failed: {e}")
        return None, 0

def create_car():
    response_text, status = make_request("POST", f"{BASE_URL}/cars/", {
        "make": "Mahindra",
        "model": "Scorpio-N",
        "year": 2025,
        "daily_rate": 100.0,
        "available": True
    })
    if status == 200:
        return json.loads(response_text)
    else:
        print(f"Failed to create car: {response_text}")
        return None

def create_rental(car_id, start_date, end_date):
    print(f"Rent: {start_date} to {end_date}")
    return make_request("POST", f"{BASE_URL}/cars/{car_id}/rent", {
        "user_name": "TestUser",
        "start_date": start_date,
        "end_date": end_date
    })

def test_logic():
    print("Creating test car...")
    car = create_car()
    if not car:
        return

    car_id = car["id"]
    print(f"Created car {car_id}")

    # Case 1: Rent Dec 12-13
    print("\nAttempting to rent Dec 12-13 (Should Succeed)")
    text, status = create_rental(car_id, "2025-12-12T10:00:00", "2025-12-13T10:00:00")
    print(f"Status: {status}")
    if status == 200:
        print("PASS")
    else:
        print(f"FAIL: {text}")

    # Case 2: Rent Dec 12-13 again
    print("\nAttempting to rent Dec 12-13 again (Should Fail)")
    text, status = create_rental(car_id, "2025-12-12T10:00:00", "2025-12-13T10:00:00")
    print(f"Status: {status}")
    if status == 400 and "not available" in text.lower():
        print("PASS")
    else:
        print(f"FAIL: {text}")

    # Case 3: Rent Dec 14-15
    print("\nAttempting to rent Dec 14-15 (Should Succeed)")
    text, status = create_rental(car_id, "2025-12-14T10:00:00", "2025-12-15T10:00:00")
    print(f"Status: {status}")
    if status == 200:
        print("PASS")
    else:
        print(f"FAIL: {text}")

if __name__ == "__main__":
    try:
        # Check if server is up
        _, status = make_request("GET", f"{BASE_URL}/debug")
        if status == 200:
             test_logic()
        else:
             print("Server returned non-200 for debug")
    except Exception as e:
        print(f"Server might be down or error: {e}")
