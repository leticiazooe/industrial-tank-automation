@echo off
cd /d "%~dp0"
echo Tanque Industrial - simulacao local
echo Abra http://127.0.0.1:8000 no navegador.
where py >nul 2>nul
if errorlevel 1 (
    python 06-hmi\server.py
) else (
    py -3 06-hmi\server.py
)
pause
