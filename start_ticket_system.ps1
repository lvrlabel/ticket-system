# Установка кодировки UTF-8
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "    ЗАПУСК ТИКЕТНОЙ СИСТЕМЫ" -ForegroundColor Cyan  
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Находим файл main.py
$mainPyPath = Get-ChildItem -Path $env:USERPROFILE -Recurse -Name "main.py" -ErrorAction SilentlyContinue | 
              Where-Object { $_ -like "*Тикет*" -or $_ -like "*ticket*" } | 
              Select-Object -First 1

if (-not $mainPyPath) {
    Write-Host "ОШИБКА: Файл main.py не найден!" -ForegroundColor Red
    Write-Host "Убедитесь, что тикетная система создана." -ForegroundColor Yellow
    Read-Host "Нажмите Enter для выхода"
    exit 1
}

$projectDir = Split-Path (Join-Path $env:USERPROFILE $mainPyPath) -Parent
Write-Host "Найдена директория проекта: $projectDir" -ForegroundColor Green

# Переходим в директорию проекта
Set-Location $projectDir

# Проверяем и создаем папку static
if (-not (Test-Path "static")) {
    New-Item -ItemType Directory -Name "static" -Force | Out-Null
    Write-Host "Создана папка static" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Запуск сервера..." -ForegroundColor Green
Write-Host ""
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "   ОТКРОЙТЕ БРАУЗЕР: http://localhost:8001" -ForegroundColor Yellow
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Для остановки нажмите Ctrl+C" -ForegroundColor Red
Write-Host ""

# Запуск сервера
try {
    & py main.py
} catch {
    Write-Host "Ошибка запуска: $_" -ForegroundColor Red
    Read-Host "Нажмите Enter для выхода"
}
