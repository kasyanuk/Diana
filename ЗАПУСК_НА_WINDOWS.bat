@echo off
chcp 65001 >nul
cd /d "%~dp0"
py app.py
if errorlevel 1 (
  echo.
  echo Не удалось запустить сайт. Проверь, установлен ли Python 3.10 или новее.
  pause
)
