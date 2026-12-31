@echo off
setlocal
cd /d "%~dp0"
if not exist "%~dp0system\python\pythonw.exe" (
  echo Extract the complete ScreenTransporter HTTPS Internet Selectable Port Broadcaster folder first.
  pause
  exit /b 1
)
if not exist "%~dp0system\tools\ffmpeg.exe" goto setup
if not exist "%~dp0system\tools\ffprobe.exe" goto setup
goto launch
:setup
"%~dp0system\python\python.exe" "%~dp0system\prepare_ffmpeg.py"
if errorlevel 1 (
  echo FFmpeg setup failed. Check your Internet connection and try again.
  pause
  exit /b 1
)
:launch
start "" "%~dp0system\python\pythonw.exe" "%~dp0system\appliance.py" --internet
