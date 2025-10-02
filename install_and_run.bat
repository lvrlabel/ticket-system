@echo off
chcp 65001 >nul
echo ========================================
echo    УСТАНОВКА И ЗАПУСК ТИКЕТНОЙ СИСТЕМЫ
echo ========================================
echo.

REM Переходим в директорию скрипта
cd /d "%~dp0"

echo Текущая директория: %CD%
echo.

REM Проверяем наличие main.py
if not exist "main.py" (
    echo ОШИБКА: Файл main.py не найден!
    echo Убедитесь, что вы запускаете скрипт из папки с тикетной системой.
    echo.
    pause
    exit /b 1
)

echo Проверка и создание папки static...
if not exist "static" (
    mkdir static
    echo Папка static создана
) else (
    echo Папка static уже существует
)

echo.
echo Установка зависимостей...
py -m pip install fastapi==0.115.0 uvicorn==0.32.0 sqlalchemy==2.0.36 python-multipart==0.0.12 jinja2==3.1.4 "python-jose[cryptography]==3.3.0" "passlib[bcrypt]==1.7.4" aiofiles==24.1.0

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ОШИБКА: Не удалось установить зависимости!
    echo Проверьте подключение к интернету и наличие Python.
    pause
    exit /b 1
)

echo.
echo ===============================================
echo    ЗАПУСК СЕРВЕРА НА ПОРТУ 8001
echo ===============================================
echo.
echo Откройте браузер и перейдите по адресу:
echo http://localhost:8001
echo.
echo Для остановки нажмите Ctrl+C
echo.

py main.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ОШИБКА: Не удалось запустить сервер!
    pause
)

echo.
echo Сервер остановлен.
pause
