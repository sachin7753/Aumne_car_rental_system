# Setup Script for Car Rental System

Write-Host "Setting up Car Rental System..." -ForegroundColor Green

# 1. Backend Setup
Write-Host "Installing Backend Dependencies..."
pip install -r backend/requirements.txt
if ($LASTEXITCODE -ne 0) { Write-Error "Backend dependency installation failed"; exit $LASTEXITCODE }

Write-Host "Initializing and Seeding Database..."
python backend/seed_db.py
if ($LASTEXITCODE -ne 0) { Write-Error "Database seeding failed"; exit $LASTEXITCODE }

# 2. Frontend Setup
Write-Host "Installing Frontend Dependencies..."
cd frontend
cmd /c npm install
if ($LASTEXITCODE -ne 0) { Write-Error "Frontend dependency installation failed"; exit $LASTEXITCODE }
cd ..

Write-Host "Setup Complete!" -ForegroundColor Green
