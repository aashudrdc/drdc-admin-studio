@echo off
setlocal
cd /d "%~dp0"
echo DRDC publisher setup. Only the repository owner needs to run this.
where py >nul 2>nul
if errorlevel 1 goto usepython
py -3 "%~dp0personalize.py"
goto result
:usepython
python "%~dp0personalize.py"
:result
if errorlevel 1 echo Setup did not complete. See the message above.
pause
endlocal
