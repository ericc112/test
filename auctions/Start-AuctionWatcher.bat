@echo off
title Auction Watcher
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel% neq 0 (
  echo Python was not found on this PC.
  echo Install it from https://www.python.org/downloads/ and tick "Add python.exe to PATH".
  echo Then run this file again.
  pause
  exit /b 1
)
echo Leave this window OPEN while you use Auction Watcher. Close it to stop.
py -m watcher
pause
