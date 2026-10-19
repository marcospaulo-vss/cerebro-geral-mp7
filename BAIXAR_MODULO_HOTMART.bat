@echo off
title MP7 - Extrator de Modulos Hotmart
color 0B
chcp 65001 >nul

echo ============================================================
echo   MP7 ENGINE - EXTRATOR DE MODULOS EM LOTE (HOTMART)
echo ============================================================
echo.
echo Cole o link da aula da Hotmart abaixo.
echo (Ou apenas aperte [ENTER] para usar a aula atual):
echo.
set /p URL_HOTMART="Link: "

if "%URL_HOTMART%"=="" (
    set URL_HOTMART=https://hotmart.com/pt-BR/club/blackfridayinfinita/products/4594958/content/V4VdxvMx72?track=RE4zYXQOld
)

echo.
echo ============================================================
echo [MP7] ABRINDO O NAVEGADOR VISIVEL NA SUA TELA...
echo ============================================================
echo.
echo 1. O navegador vai abrir mostrando a Hotmart.
echo 2. Se pedir login, digite seu e-mail e sua senha.
echo 3. Assim que a aula carregar na tela, o robo vai detectar
echo    e transcrever todas as aulas do modulo sozinho!
echo.

"%LOCALAPPDATA%\Programs\Python\Python312\python.exe" -u "%~dp0mp7-engine\hotmart_modulo_transcriber.py" "%URL_HOTMART%"

echo.
echo ============================================================
echo   EXTRACAO CONCLUIDA!
echo ============================================================
echo.
echo As transcricoes foram salvas em:
echo %~dp0transcricoes_web
echo.
pause
