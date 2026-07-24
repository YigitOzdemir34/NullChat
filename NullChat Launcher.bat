@echo off
title NullChat Launcher
color 0A

echo ===================================================
echo   Welcome to NullChat - Encrypted P2P CLI Node
echo ===================================================
echo.

:: Verify Python installation
python --version >nul 2>&1
if %errorlevel% neq 0 (
    color 0C
    echo [!] ERROR: Python is not detected in PATH!
    echo [!] Please install Python 3.x and ensure it is added to your environment variables.
    pause
    exit /b
)

:GET_PORTS
set /p "rx=[-] Enter Receiver Port (Rx) [e.g. 8000]: "
if "%rx%"=="" goto GET_PORTS

set /p "ip_adr=[-] Enter Target IP Address [e.g. 192.168.1.5 or localhost]: "
if "%ip_adr%"=="" goto GET_PORTS

set /p "tx=[-] Enter Transmitter Port (Tx) [e.g. 8001]: "
if "%tx%"=="" goto GET_PORTS

cls
echo ===================================================
echo  Initializing NullChat Node...
echo  Rx Port: %rx% ^| Target: %ip_adr%:%tx%
echo ===================================================
echo.

python NullChat.py %rx% %ip_adr% %tx%

pause