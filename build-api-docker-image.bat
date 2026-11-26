@echo off

for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMddHHmm"') do set DATETIME=%%i

docker build --no-cache -t ghcr.io/nfdi4nergy/villas-semantic-configuration-api:%DATETIME% -f vsc-api\Dockerfile .
