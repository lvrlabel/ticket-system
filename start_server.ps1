Write-Host "========================================" -ForegroundColor Cyan
Write-Host "    ЗАПУСК ТИКЕТНОЙ СИСТЕМЫ" -ForegroundColor Cyan  
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Переходим в директорию скрипта
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

Write-Host "Проверка зависимостей..." -ForegroundColor Yellow
try {
    py -c "import fastapi, uvicorn, sqlalchemy" 2>$null
    Write-Host "✅ Все зависимости установлены" -ForegroundColor Green
} catch {
    Write-Host "❌ Устанавливаем зависимости..." -ForegroundColor Red
    py -m pip install fastapi==0.115.0 uvicorn==0.32.0 sqlalchemy==2.0.36 python-multipart==0.0.12 jinja2==3.1.4 "python-jose[cryptography]==3.3.0" "passlib[bcrypt]==1.7.4" aiofiles==24.1.0
}

Write-Host ""
Write-Host "Создание папки static..." -ForegroundColor Yellow
if (!(Test-Path "static")) {
    New-Item -ItemType Directory -Name "static" -Force | Out-Null
    Write-Host "✅ Папка static создана" -ForegroundColor Green
} else {
    Write-Host "✅ Папка static уже существует" -ForegroundColor Green
}

Write-Host ""
Write-Host "🚀 Запуск сервера..." -ForegroundColor Green
Write-Host "🌐 Откройте браузер и перейдите на: http://localhost:8000" -ForegroundColor Cyan
Write-Host "📝 Для остановки нажмите Ctrl+C" -ForegroundColor Yellow
Write-Host ""

# Запуск сервера
py main.py
