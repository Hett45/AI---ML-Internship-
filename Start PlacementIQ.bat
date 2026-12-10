@echo off
setlocal
title PlacementIQ - Campus Placement Analytics
cd /d "%~dp0PlacementIQ"
if errorlevel 1 goto missing_project

if not exist ".venv\Scripts\python.exe" goto missing_python
if not exist "app.py" goto missing_project

echo Starting PlacementIQ...
echo Your browser will open automatically.
echo Keep this window open while using the app.
echo To stop the app, close this window.
echo.

rem Reuse the project's existing local server when it is already running.
powershell.exe -NoProfile -Command "try { $response = Invoke-WebRequest -UseBasicParsing -Uri 'http://127.0.0.1:8502/_stcore/health' -TimeoutSec 2; if ($response.StatusCode -eq 200 -and $response.Content.Trim() -eq 'ok') { Start-Process 'http://127.0.0.1:8502'; exit 0 } } catch {}; exit 1"
if not errorlevel 1 exit /b 0

".venv\Scripts\python.exe" -m streamlit run "app.py" --server.address 127.0.0.1 --server.port 8502 --server.headless false --browser.serverAddress 127.0.0.1 --browser.gatherUsageStats false
if errorlevel 1 (
    echo.
    echo PlacementIQ could not start. Please share the error above for help.
    pause
)
exit /b

:missing_python
echo The PlacementIQ Python environment is missing.
echo Please restore the project's .venv folder or follow the README setup steps.
pause
exit /b 1

:missing_project
echo The PlacementIQ project folder or app.py could not be found.
echo Keep this launcher beside the PlacementIQ folder.
pause
exit /b 1
