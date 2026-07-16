@echo off
echo ===================================================
echo [STAGE 1] Syncing Databases via CSV Export Engine...
echo ===================================================
if exist ..\.venv\Scripts\python.exe (
    ..\.venv\Scripts\python.exe csv_export.py
) else if exist .\.venv\Scripts\python.exe (
    .\.venv\Scripts\python.exe csv_export.py
) else (
    python csv_export.py
)

echo.
echo ===================================================
echo [STAGE 2] Launching Database Management System CLI...
echo ===================================================
if exist ..\.venv\Scripts\python.exe (
    ..\.venv\Scripts\python.exe main.py
) else if exist .\.venv\Scripts\python.exe (
    .\.venv\Scripts\python.exe main.py
) else (
    python main.py
)

pause