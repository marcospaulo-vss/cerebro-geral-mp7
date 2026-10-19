@echo off
title MP7 - Login Hotmart Permanente
color 0A
echo ============================================================
echo   MP7 ENGINE - CONECTAR LOGIN HOTMART
echo ============================================================
echo.
"%LOCALAPPDATA%\Programs\Python\Python312\python.exe" "%~dp0mp7-engine\login_hotmart.py"
pause
