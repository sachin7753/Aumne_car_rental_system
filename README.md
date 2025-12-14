# Car Rental System

## How to Run

### Automated Start
The easiest way to run the entire system (Backend + Frontend) is using the PowerShell script:
```powershell
.\scripts\run.ps1
```

If you see a security error, run this instead:
```powershell
PowerShell -ExecutionPolicy Bypass -File .\scripts\run.ps1
```

### Manual Start

**Backend** (Port 8001):
```powershell
uvicorn backend.api_server:app --reload --port 8001
```

**Frontend** (Port 5173):
```powershell
cd frontend
npm run dev
```

## Testing

Run backend tests:
```powershell
pytest backend/tests
```
"# Aumne_car_rental_system" 
