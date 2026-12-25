@echo off
cd /d "%~dp0"
python run_uai.py
if errorlevel 1 (
  echo.
  echo UAI could not start. Check that Python 3.10+ is installed.
  pause
)
