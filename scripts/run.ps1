# Run Script for Car Rental System

Write-Host "Starting Car Rental System..." -ForegroundColor Green

# Start Backend
Write-Host "Starting Backend (Port 8001)..."
$backendProcess = Start-Process -FilePath "python" -ArgumentList "-m", "uvicorn", "backend.api_server:app", "--reload", "--port", "8001" -PassThru -NoNewWindow

# Start Frontend
Write-Host "Starting Frontend (Port 5173)..."
cd frontend
$frontendProcess = Start-Process -FilePath "cmd" -ArgumentList "/c npm run dev" -PassThru -NoNewWindow
cd ..

Write-Host "System Running!"
Write-Host "Backend: http://localhost:8000/docs"
Write-Host "Frontend: http://localhost:5173"
Write-Host "Press any key to stop..."

$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

Stop-Process -Id $backendProcess.Id -Force
Stop-Process -Id $frontendProcess.Id -Force

Write-Host "Stopped."
