# run_app.ps1
# Starts both Backend and Frontend in separate windows

Write-Host "Launching Review Analysis System..." -ForegroundColor Cyan

# 1. Start the Backend
Write-Host "Starting Backend server..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", ".\venv\Scripts\Activate.ps1; cd backend; python app.py"

# 2. Wait a moment for backend initialization
Start-Sleep -Seconds 2

# 3. Start the Frontend
Write-Host "Starting Frontend dev server..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd frontend; npm run dev"

Write-Host "`nReady! Two terminal windows have been opened." -ForegroundColor Cyan
Write-Host "Open the URL shown in the Frontend window to access the Dashboard." -ForegroundColor Gray
