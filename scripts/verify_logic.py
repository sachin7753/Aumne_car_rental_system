import json
import http.client
import urllib.parse

PORT = 8001
HOST = "localhost"

def request(method, path, body=None):
    conn = http.client.HTTPConnection(HOST, PORT)
    headers = {"Content-Type": "application/json"}
    
    json_body = json.dumps(body) if body else None
    conn.request(method, path, body=json_body, headers=headers)
    
    response = conn.getresponse()
    data = response.read().decode()
    conn.close()
    
    try:
        return response.status, json.loads(data)
    except:
        return response.status, data

def print_result(step, success, detail):
    symbol = "[OK]" if success else "[FAIL]"
    print(f"{symbol} {step}: {detail}")

def run_test():
    print("--- Starting Business Logic Verification ---")

    # 1. Get a car
    status, cars = request("GET", "/cars/")
    if status != 200:
        print_result("Fetch Cars", False, f"Failed: {status}")
        return
    
    if not cars:
        print_result("Fetch Cars", False, "No cars found")
        return
    
    car = cars[0]
    car_id = car['id']
    print_result("Fetch Cars", True, f"Using Car ID {car_id} ({car['make']} {car['model']})")

    # Dates
    start_date = "2025-01-01T10:00:00"
    end_date = "2025-01-05T10:00:00"
    overlap_start = "2025-01-03T10:00:00"
    overlap_end = "2025-01-07T10:00:00"

    # 2. Rent Car (Should Succeed)
    payload = {
        "user_name": "Test User 1",
        "start_date": start_date,
        "end_date": end_date
    }
    status, data = request("POST", f"/cars/{car_id}/rent", payload)
    if status == 200:
        rental_id = data['id']
        print_result("Rent Car A (Initial)", True, f"Success, Rental ID: {rental_id}")
    else:
        print_result("Rent Car A (Initial)", False, f"Failed: {data}")
        return

    # 3. Try Overlap Rent (Should Fail)
    overlap_payload = {
        "user_name": "Test User 2",
        "start_date": overlap_start,
        "end_date": overlap_end
    }
    status, data = request("POST", f"/cars/{car_id}/rent", overlap_payload)
    if status == 400 and "not available" in str(data):
        print_result("Prevent Overlap", True, f"Correctly blocked: {data['detail']}")
    else:
        print_result("Prevent Overlap", False, f"Failed to block or wrong error: {status} {data}")

    # 4. Cancel Rental
    status, data = request("DELETE", f"/rentals/{rental_id}")
    if status == 200:
        print_result("Cancel Rental", True, "Rental cancelled")
    else:
        print_result("Cancel Rental", False, f"Failed to cancel: {data}")

    # 5. Retry Overlap Rent (Should Succeed now)
    status, data = request("POST", f"/cars/{car_id}/rent", overlap_payload)
    if status == 200:
        print_result("Rent after Cancel", True, "Success, car became available again")
        # Cleanup
        new_rental_id = data['id']
        request("DELETE", f"/rentals/{new_rental_id}")
    else:
        print_result("Rent after Cancel", False, f"Failed: {data}")

if __name__ == "__main__":
    try:
        run_test()
    except Exception as e:
        print(f"Error running test: {e}")
