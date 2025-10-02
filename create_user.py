#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import os
import sys
from passlib.context import CryptContext

# Настройка кодировки для Windows
if sys.platform == "win32":
    os.system("chcp 65001 >nul")

print("=== СОЗДАНИЕ ПОЛЬЗОВАТЕЛЯ ===")
print()

# Настройка хеширования паролей с исправлением
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password):
    # ИСПРАВЛЕНИЕ: ограничиваем длину пароля до 72 байт
    if len(password.encode('utf-8')) > 72:
        password = password[:72]
        print(f"⚠️  Пароль обрезан до 72 символов: {password}")
    return pwd_context.hash(password)

# Создаем/подключаемся к базе данных
conn = sqlite3.connect('tickets.db')
cursor = conn.cursor()

# Создаем таблицу пользователей если не существует
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR UNIQUE NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    hashed_password VARCHAR NOT NULL,
    is_agent BOOLEAN DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

# Запрашиваем данные пользователя
print("Введите данные для нового пользователя:")
username = input("Имя пользователя: ").strip()
email = input("Email: ").strip()
password = input("Пароль (6-20 символов): ").strip()

# Проверяем длину пароля
if len(password) < 6:
    print("❌ Пароль слишком короткий! Минимум 6 символов.")
    input("Нажмите Enter для выхода...")
    sys.exit(1)

if len(password) > 20:
    print("⚠️  Пароль длинный, будет обрезан до 20 символов для безопасности")
    password = password[:20]

# Спрашиваем про роль
is_agent_input = input("Агент поддержки? (y/n): ").strip().lower()
is_agent = is_agent_input in ['y', 'yes', 'да', 'д']

try:
    # Проверяем, существует ли пользователь
    cursor.execute("SELECT id FROM users WHERE username = ? OR email = ?", (username, email))
    if cursor.fetchone():
        print("❌ Пользователь с таким именем или email уже существует!")
        input("Нажмите Enter для выхода...")
        sys.exit(1)
    
    # Хешируем пароль
    hashed_password = get_password_hash(password)
    
    # Создаем пользователя
    cursor.execute('''
    INSERT INTO users (username, email, hashed_password, is_agent)
    VALUES (?, ?, ?, ?)
    ''', (username, email, hashed_password, is_agent))
    
    conn.commit()
    
    print()
    print("✅ Пользователь создан успешно!")
    print(f"   Логин: {username}")
    print(f"   Email: {email}")
    print(f"   Роль: {'Агент поддержки' if is_agent else 'Клиент'}")
    print()
    print("Теперь можете войти в систему:")
    print("http://localhost:8001/login")
    
except Exception as e:
    print(f"❌ Ошибка создания пользователя: {e}")

finally:
    conn.close()

input("Нажмите Enter для выхода...")
