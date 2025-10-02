# -*- coding: utf-8 -*-
import requests
import time
import sys

# Настройка кодировки для Windows
if sys.platform == "win32":
    import os
    os.system("chcp 65001 >nul")

print("Тестирование регистрации...")

# Проверяем доступность сервера
try:
    response = requests.get("http://localhost:8001", timeout=5)
    print(f"Сервер доступен! Статус: {response.status_code}")
except requests.exceptions.ConnectionError:
    print("ОШИБКА: Сервер не запущен!")
    print("Запустите install_and_run.bat и попробуйте снова.")
    input("Нажмите Enter для выхода...")
    sys.exit(1)

# Тестируем регистрацию
try:
    # Получаем страницу регистрации
    reg_page = requests.get("http://localhost:8001/register", timeout=5)
    print(f"Страница регистрации доступна: {reg_page.status_code}")
    
    # Тестовые данные для регистрации
    test_data = {
        "username": "testuser",
        "email": "test@example.com", 
        "password": "testpass123",
        "is_agent": False
    }
    
    # Отправляем POST запрос на регистрацию
    reg_response = requests.post("http://localhost:8001/register", data=test_data, timeout=10)
    
    if reg_response.status_code == 200:
        if "error" in reg_response.text.lower():
            print("ОШИБКА в регистрации - проверьте логи сервера")
        else:
            print("Регистрация прошла успешно!")
    elif reg_response.status_code == 302:
        print("Регистрация успешна - перенаправление на страницу входа")
    else:
        print(f"Неожиданный статус: {reg_response.status_code}")
        
except Exception as e:
    print(f"Ошибка при тестировании: {e}")

print("\nОткройте браузер и перейдите на http://localhost:8001")
input("Нажмите Enter для выхода...")
