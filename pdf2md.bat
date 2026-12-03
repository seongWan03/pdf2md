@echo off
rem Usage: pdf2md.bat <file.pdf> [-o <output dir>] [--images]
setlocal
rem Do not run uv/python from the current (possibly untrusted) directory
set "NoDefaultCurrentDirectoryInExePath=1"
set "S=%~dp0skills\pdf2md\scripts\pdf2md.py"
rem No parenthesized blocks below: a ")" in an argument would break them
where $PATH:uv >nul 2>nul
if errorlevel 1 goto nouv
rem --no-config: never read uv.toml/pyproject.toml from the working directory
uv run -q --no-config "%S%" %*
exit /b %errorlevel%
:nouv
python "%S%" %*
exit /b %errorlevel%
