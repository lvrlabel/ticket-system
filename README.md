# 🎫 Ticket System / Тикетная система

Modern web-based ticket management system built with FastAPI and Bootstrap.

Современная веб-система управления тикетами на FastAPI и Bootstrap.

## ✨ Features / Возможности

### 👥 User Management / Управление пользователями
- **Clients**: Create tickets, view own tickets, add comments
- **Support Agents**: View all tickets, assign tickets, manage statuses and priorities

- **Клиенты**: Создание тикетов, просмотр своих тикетов, добавление комментариев  
- **Агенты поддержки**: Просмотр всех тикетов, назначение тикетов, управление статусами и приоритетами

### 🎯 Ticket Features / Функции тикетов
- ✅ Create, view, edit tickets / Создание, просмотр, редактирование тикетов
- ✅ Status system: new, in progress, resolved, closed / Система статусов: новый, в работе, решен, закрыт
- ✅ Priority levels: low, medium, high, critical / Приоритеты: низкий, средний, высокий, критический
- ✅ Ticket assignment to agents / Назначение тикетов агентам
- ✅ Comment system / Система комментариев
- ✅ Creation and update timestamps / Временные метки создания и обновления

### 🔐 Security / Безопасность
- ✅ User registration and authentication / Регистрация и аутентификация пользователей
- ✅ JWT tokens for sessions / JWT токены для сессий
- ✅ Password hashing with bcrypt / Хеширование паролей с bcrypt
- ✅ Role-based access control / Разграничение прав доступа

### 🎨 Interface / Интерфейс
- ✅ Modern design with Bootstrap 5 / Современный дизайн с Bootstrap 5
- ✅ Responsive layout for all devices / Адаптивная верстка для всех устройств
- ✅ Font Awesome icons / Иконки Font Awesome
- ✅ Color-coded priorities and statuses / Цветовая индикация приоритетов и статусов

## 🚀 Quick Start / Быстрый старт

### Requirements / Требования
- Python 3.7+
- pip

### Installation / Установка

1. **Clone the repository / Клонируйте репозиторий**
```bash
git clone https://github.com/yourusername/ticket-system.git
cd ticket-system
```

2. **Install dependencies / Установите зависимости**
```bash
pip install -r requirements.txt
```

3. **Run the server / Запустите сервер**
```bash
python main.py
```

4. **Open browser / Откройте браузер**
```
http://localhost:8001
```

## 📖 Usage / Использование

### First Run / Первый запуск

1. **Register / Зарегистрируйтесь** at `/register`
   - Fill the registration form / Заполните форму регистрации
   - Check "I am a support agent" for admin rights / Отметьте "Я агент поддержки" для прав администратора

2. **Login / Войдите** at `/login`

### For Clients / Для клиентов

1. **Create ticket / Создание тикета**:
   - Click "Create Ticket" / Нажмите "Создать тикет"
   - Fill title and description / Заполните заголовок и описание
   - Select priority / Выберите приоритет

2. **View tickets / Просмотр тикетов**:
   - Home page shows your tickets / Главная страница показывает ваши тикеты
   - Click "View" for details / Нажмите "Просмотр" для деталей

3. **Comments / Комментарии**:
   - Add comments in ticket detail view / Добавляйте комментарии в детальном просмотре

### For Support Agents / Для агентов поддержки

1. **Manage tickets / Управление тикетами**:
   - View all tickets in system / Просматривайте все тикеты в системе
   - Assign tickets to yourself or other agents / Назначайте тикеты себе или другим агентам
   - Change statuses and priorities / Изменяйте статусы и приоритеты

2. **Work with tickets / Работа с тикетами**:
   - View all or only assigned tickets / Просматривайте все или только назначенные тикеты
   - Add comments / Добавляйте комментарии
   - Update status as you resolve issues / Обновляйте статус по мере решения проблем

## 🛠 Technical Details / Технические детали

### Architecture / Архитектура
- **Backend**: FastAPI (Python)
- **Frontend**: HTML + CSS + JavaScript + Bootstrap 5
- **Database**: SQLite
- **Authentication**: JWT tokens
- **Templates**: Jinja2

### Project Structure / Структура проекта
```
├── main.py              # Main FastAPI application / Основное приложение FastAPI
├── requirements.txt     # Python dependencies / Зависимости Python
├── tickets.db          # SQLite database (auto-created) / База данных SQLite (создается автоматически)
├── templates/          # HTML templates / HTML шаблоны
│   ├── base.html       # Base template / Базовый шаблон
│   ├── index.html      # Home page / Главная страница
│   ├── login.html      # Login page / Страница входа
│   ├── register.html   # Registration page / Страница регистрации
│   ├── create_ticket.html    # Create ticket / Создание тикета
│   └── ticket_detail.html    # Ticket details / Детальный просмотр тикета
└── static/             # Static files / Статические файлы
```

### API Endpoints

#### Authentication / Аутентификация
- `GET /login` - Login page / Страница входа
- `POST /login` - Login / Вход в систему
- `GET /register` - Registration page / Страница регистрации
- `POST /register` - Register user / Регистрация пользователя
- `GET /logout` - Logout / Выход из системы

#### Tickets / Тикеты
- `GET /` - Home page with ticket list / Главная страница со списком тикетов
- `GET /create-ticket` - Create ticket page / Страница создания тикета
- `POST /create-ticket` - Create new ticket / Создание нового тикета
- `GET /ticket/{id}` - View ticket / Просмотр тикета
- `POST /ticket/{id}/comment` - Add comment / Добавление комментария
- `POST /ticket/{id}/update` - Update ticket (agents only) / Обновление тикета (только агенты)

## 🔧 Configuration / Настройка

### Change Secret Key / Изменение секретного ключа
In `main.py` change:
```python
SECRET_KEY = "your-secret-key-here"  # Replace with your key / Замените на свой ключ
```

### Database Configuration / Настройка базы данных
Default uses SQLite. For PostgreSQL or MySQL:
1. Install appropriate driver / Установите соответствующий драйвер
2. Change `SQLALCHEMY_DATABASE_URL` in `main.py`

### Session Time / Время сессии
Change `ACCESS_TOKEN_EXPIRE_MINUTES` to modify session lifetime.

## 🎨 Customization / Кастомизация

### Priority Colors / Цвета приоритетов
In `templates/base.html` in `<style>` section:
```css
.priority-низкий { color: #28a745; }      /* Green / Зеленый */
.priority-средний { color: #ffc107; }     /* Yellow / Желтый */
.priority-высокий { color: #fd7e14; }     /* Orange / Оранжевый */
.priority-критический { color: #dc3545; } /* Red / Красный */
```

### Status Colors / Цвета статусов
```css
.status-новый { background-color: #e3f2fd; }      /* Blue / Голубой */
.status-в-работе { background-color: #fff3e0; }   /* Orange / Оранжевый */
.status-решен { background-color: #e8f5e8; }      /* Green / Зеленый */
.status-закрыт { background-color: #f5f5f5; }     /* Gray / Серый */
```

## 🐛 Troubleshooting / Устранение неполадок

### Startup Issues / Проблемы с запуском
1. Ensure Python 3.7+ is installed / Убедитесь, что установлен Python 3.7+
2. Check all dependencies: `pip install -r requirements.txt`
3. Verify port 8001 is free / Проверьте, что порт 8001 свободен

### Database Issues / Проблемы с базой данных
1. Delete `tickets.db` file to recreate database / Удалите файл `tickets.db` для пересоздания базы
2. Restart application / Перезапустите приложение

### Authentication Issues / Проблемы с аутентификацией
1. Clear browser cookies / Очистите cookies браузера
2. Check username and password / Проверьте правильность логина и пароля

## 📝 License / Лицензия

This project is created for demonstration purposes. Feel free to use and modify the code.

Этот проект создан для демонстрационных целей. Вы можете свободно использовать и модифицировать код.

## 🤝 Contributing / Поддержка

If you have questions or suggestions for improvement, create an issue or send a pull request.

Если у вас есть вопросы или предложения по улучшению, создайте issue или отправьте pull request.

---

**Happy ticketing! / Приятного использования! 🎉**