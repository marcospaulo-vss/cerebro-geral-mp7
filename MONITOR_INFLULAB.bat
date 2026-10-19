@echo off
title PAINEL TURBO - INFLULAB EM TEMPO REAL
powershell -NoExit -ExecutionPolicy Bypass -File "%~dp0monitor_influlab.ps1"
pause
