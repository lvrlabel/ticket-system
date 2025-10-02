# -*- coding: utf-8 -*-
import requests
import time
import sys

# Настройка кодировки для Windows
if sys.platform == "win32":
    import os
    os.system("chcp 65001 >nul")

print("Проверка сервера...")
time.sleep(2)

try:
    response = requests.get("http://localhost:8001", timeout=5)
    print("УСПЕХ! Сервер работает!")
    print(f"Статус: {response.status_code}")
    print("URL: http://localhost:8001")
    print("Для входа перейдите на: http://localhost:8001/login")
except requests.exceptions.ConnectionError:
    print("Сервер не отвечает. Попробуйте запустить install_and_run.bat")
except Exception as e:
    print(f"Ошибка: {e}")

input("Нажмите Enter для выхода...")
