@echo off
rem Windows launcher for say.py with the Applio venv: say "Sector four is secure." [--voice mpf]
"%~dp0applio\.venv\Scripts\python.exe" "%~dp0say.py" %*
