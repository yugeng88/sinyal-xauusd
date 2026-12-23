@echo off
title GEGER Web
cd /d "%~dp0"
set "PY=python"
where py >nul 2>nul && set "PY=py"
%PY% --version >nul 2>nul || (echo Python belum terpasang. Pasang dari python.org, centang "Add python.exe to PATH". & pause & exit /b 1)

set "CFG=%USERPROFILE%\geger-kunci.bat"
if exist "%CFG%" goto jalan
set /p "TOK=Tempel token Upstash lalu Enter: "
set /p "SEC=Tempel CRON_SECRET lalu Enter: "
> "%CFG%" echo set "KV_REST_API_URL=https://enormous-wren-196667.upstash.io"
>> "%CFG%" echo set "KV_REST_API_TOKEN=%TOK%"
>> "%CFG%" echo set "CRON_SECRET=%SEC%"

:jalan
call "%CFG%"
set "KUNCI_OFFSET=1"
echo Memasang pustaka, tunggu...
%PY% -m pip install -q -r requirements.txt waitress || (echo GAGAL memasang pustaka. & pause & exit /b 1)
echo.
echo Web berjalan di port 80. JANGAN tutup jendela ini.
%PY% -m waitress --port=80 --threads=8 wsgi:app
pause
