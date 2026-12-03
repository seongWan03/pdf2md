@echo off
rem Usage: pdf2md.bat -F <file.pdf> [-L <output dir>] [--images]
setlocal
set "S=%~dp0skills\pdf2md\scripts\pdf2md.py"
where uv >nul 2>nul
if %errorlevel%==0 (
  uv run -q "%S%" %*
) else (
  python "%S%" %*
)
exit /b %errorlevel%
