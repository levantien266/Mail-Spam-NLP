@echo off
setlocal
cd /d "%~dp0"
if not exist "MailScope.html" (
    echo Extract the entire ZIP first.
    pause
    exit /b 1
)
start "" "%CD%\MailScope.html"
