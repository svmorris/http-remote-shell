@echo off
setlocal
set SCRIPT_DIR=%~dp0
set ENV_FILE=%SCRIPT_DIR%client.env
if exist "%ENV_FILE%" (
  for /f "usebackq tokens=1,* delims==" %%A in (`type "%ENV_FILE%" ^| findstr /r /v "^[#;]"`) do (
    if not "%%A"=="" set "%%A=%%B"
  )
)
if not defined IP set IP=192.168.0.22
if not defined PORT set PORT=42068
if not defined DIGEST set DIGEST=69ada40887a2d807f9796aaa5db4874c55e6b3fe0a61190f95986fc4c2596b16
if not defined HOST_OS set HOST_OS=win
set CLIENT=%SCRIPT_DIR%dist\client.exe
if not exist "%CLIENT%" (
  echo client.exe not found at "%CLIENT%"
  exit /b 1
)
set RUNARGS=%*
if /i "%~1"=="--ps" (
  set "PSARG=%~2"
  shift
  shift
  set RUNARGS=--cmd "powershell -NoProfile -Command %PSARG%" %*
)
"%CLIENT%" %HOST_OS% %IP% %PORT% --pass-digest "%DIGEST%" %RUNARGS%
set EXITCODE=%ERRORLEVEL%
endlocal & exit /b %EXITCODE%
