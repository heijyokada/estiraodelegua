@echo off
cd /d "%~dp0"
rem Abre o app neste computador (precisa do Python). O save fica guardado neste navegador.
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8780 " ^| findstr LISTENING') do taskkill /F /PID %%a >nul 2>&1
start "" /min python serve.py 8780
timeout /t 2 >nul
start "" "http://localhost:8780/index.html"
