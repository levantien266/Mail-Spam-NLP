@echo off
setlocal
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PY=.venv\Scripts\python.exe"
if exist "%PY%" goto packages
echo [1/3] Creating a Python virtual environment...
py -3.12 -c "import sys" >nul 2>&1
if not errorlevel 1 (
    py -3.12 -m venv .venv
    goto packages
)
py -3.11 -c "import sys" >nul 2>&1
if not errorlevel 1 (
    py -3.11 -m venv .venv
    goto packages
)
python -c "import sys;sys.exit(sys.version_info[:2] not in [(3,11),(3,12)])" >nul 2>&1
if errorlevel 1 goto needpython
python -m venv .venv
:packages
if not exist "%PY%" goto failed
echo [2/3] Checking packages...
"%PY%" -c "from importlib.metadata import version;from pathlib import Path;import sys;sys.exit(any(version(n)!=v for n,v in (s.split('==') for s in Path('requirements.txt').read_text().splitlines() if s)))" >nul 2>&1
if not errorlevel 1 goto launch
"%PY%" -m pip install --disable-pip-version-check --only-binary=:all: -r requirements.txt
if errorlevel 1 goto failed
:launch
if /i "%~1"=="data" goto prepare
if /i "%~1"=="qa" goto tests
echo [3/3] 72 configurations across 5 folds. This may take several minutes.
"%PY%" -u train.py --final
if errorlevel 1 goto failed
echo Training complete. Opening the NEW model in results\final.
start "" "%CD%\results\final\MailScope.html"
pause
exit /b 0
:tests
echo [3/3] Running the test suite...
"%PY%" -m unittest discover -s tests -v
if errorlevel 1 goto failed
pause
exit /b 0
:prepare
echo [3/3] Downloading and cleaning English and Vietnamese datasets...
"%PY%" -u prepare.py
if errorlevel 1 goto failed
"%PY%" review.py
if errorlevel 1 goto failed
echo See local\vietnamese.csv and local\spamassassin.csv.
start "" "%CD%\local"
pause
exit /b 0
:needpython
echo Please install 64-bit Python 3.12 from python.org and enable PATH.
echo Then run TRAIN.cmd again. See README.md for manual steps.
pause
exit /b 1
:failed
echo Startup failed. Check the error above and README.md.
pause
exit /b 1
