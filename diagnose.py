# -*- coding: utf-8 -*-
import requests
import sys
import os

# Настройка кодировки для Windows
if sys.platform == "win32":
    os.system("chcp 65001 >nul")

print("=== ДИАГНОСТИКА ТИКЕТНОЙ СИСТЕМЫ ===")
print()

# Проверяем основные страницы
pages_to_test = [
    ("Главная страница", "http://localhost:8001"),
    ("Страница входа", "http://localhost:8001/login"),
    ("Страница регистрации", "http://localhost:8001/register")
]

for name, url in pages_to_test:
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"✅ {name}: OK (статус {response.status_code})")
        else:
            print(f"⚠️  {name}: статус {response.status_code}")
    except requests.exceptions.ConnectionError:
        print(f"❌ {name}: сервер не отвечает")
    except Exception as e:
        print(f"❌ {name}: ошибка - {e}")

print()
print("=== ИНСТРУКЦИИ ===")
print("1. Откройте браузер")
print("2. Перейдите на: http://localhost:8001")
print("3. Если не работает, попробуйте:")
print("   - http://127.0.0.1:8001")
print("   - Перезапустите браузер")
print("   - Очистите кеш браузера (Ctrl+F5)")
print()

# Тестируем регистрацию
print("=== ТЕСТ РЕГИСТРАЦИИ ===")
try:
    test_data = {
        "username": "testuser123",
        "email": "test123@example.com",
        "password": "testpass123"
    }
    
    response = requests.post("http://localhost:8001/register", data=test_data, timeout=10, allow_redirects=False)
    
    if response.status_code == 302:
        print("✅ Регистрация работает (перенаправление на /login)")
    elif response.status_code == 200:
        if "error" in response.text.lower():
            print("⚠️  Регистрация: есть ошибка в форме")
        else:
            print("✅ Регистрация: форма обработана")
    else:
        print(f"⚠️  Регистрация: неожиданный статус {response.status_code}")
        
except Exception as e:
    print(f"❌ Ошибка тестирования регистрации: {e}")

print()
input("Нажмите Enter для выхода...")
