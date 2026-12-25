@echo off
cd /d "%~dp0"
python -m core.api
if errorlevel 1 (
  echo.
  echo UAI API could not start.
  pause
)
