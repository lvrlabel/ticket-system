#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import os
from passlib.context import CryptContext

print("=== ИСПРАВЛЕНИЕ ПРОБЛЕМ С ВХОДОМ ===")
print()

# Настройка хеширования паролей
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password):
    if len(password.encode('utf-8')) > 72:
        password = password[:72]
    return pwd_context.hash(password)

# Создаем базу данных и таблицы
print("Создание базы данных...")
conn = sqlite3.connect('tickets.db')
cursor = conn.cursor()

# Создаем таблицу пользователей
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

# Создаем таблицу тикетов
cursor.execute('''
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR NOT NULL,
    description TEXT,
    status VARCHAR DEFAULT 'новый',
    priority VARCHAR DEFAULT 'средний',
    creator_id INTEGER,
    assigned_to INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (creator_id) REFERENCES users (id),
    FOREIGN KEY (assigned_to) REFERENCES users (id)
)
''')

# Создаем таблицу комментариев
cursor.execute('''
CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    ticket_id INTEGER,
    author_id INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (ticket_id) REFERENCES tickets (id),
    FOREIGN KEY (author_id) REFERENCES users (id)
)
''')

# Проверяем, есть ли пользователи
cursor.execute("SELECT COUNT(*) FROM users")
user_count = cursor.fetchone()[0]

if user_count == 0:
    print("Создание тестового пользователя...")
    
    # Создаем тестового пользователя
    test_username = "admin"
    test_email = "admin@test.com"
    test_password = "admin123"
    hashed_password = get_password_hash(test_password)
    
    cursor.execute('''
    INSERT INTO users (username, email, hashed_password, is_agent)
    VALUES (?, ?, ?, ?)
    ''', (test_username, test_email, hashed_password, True))
    
    print(f"✅ Создан тестовый пользователь:")
    print(f"   Логин: {test_username}")
    print(f"   Пароль: {test_password}")
    print(f"   Роль: Агент поддержки")
else:
    print(f"✅ В базе уже есть {user_count} пользователей")

conn.commit()
conn.close()

print()
print("=== ИНСТРУКЦИИ ===")
print("1. Откройте браузер")
print("2. Перейдите на: http://localhost:8001/login")
print("3. Войдите с данными:")
print("   Логин: admin")
print("   Пароль: admin123")
print()
print("Или создайте нового пользователя на странице регистрации")
print()
input("Нажмите Enter для выхода...")
