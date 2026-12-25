@echo off
cd /d "%~dp0"
python -m pip install --upgrade pyinstaller
if errorlevel 1 goto failed
python -m PyInstaller --noconfirm --onefile --windowed --name UAI run_uai.py
if errorlevel 1 goto failed
echo.
echo Build complete: dist\UAI.exe
pause
exit /b 0
:failed
echo.
echo Build failed. Check the Python and PyInstaller installation.
pause
exit /b 1
