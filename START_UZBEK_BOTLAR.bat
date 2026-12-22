@echo off
title Uzbek Botlar — PRO Web Platform
cd /d "%~dp0"
echo ============================================
echo   UZBEK BOTLAR sayti ishga tushirilmoqda...
echo   Sayt:  http://127.0.0.1:8080
echo   Admin: http://127.0.0.1:8080/admin
echo ============================================
start "" http://127.0.0.1:8080
python -m uvicorn app:app --host 127.0.0.1 --port 8080 --reload
pause
