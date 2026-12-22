@echo off
setlocal
cd /d "%~dp0"
echo DRDC Admin Studio - local Claude Code setup
echo This copies skills and agents to your Claude Code user directory.
echo No existing customisation will be overwritten.
where py >nul 2>nul
if errorlevel 1 goto usepython
py -3 "%~dp0install.py" --user
goto result
:usepython
python "%~dp0install.py" --user
:result
if errorlevel 1 echo Setup did not complete. See README.md for manual installation.
pause
endlocal
