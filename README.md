# TeamFinder

Платформа для поиска команды на pet-проекты. Разработчики, дизайнеры и другие специалисты могут публиковать идеи, находить команду и откликаться на проекты.

**Вариант 1:** Избранное и фильтрация пользователей.

---

## Запуск через Docker Compose (рекомендуется)

### Требования
- Docker
- Docker Compose

### Шаги

```bash
# 1. Клонируйте репозиторий
git clone <url>
cd teamfinder

# 2. Запустите проект
docker compose up --build

# 3. Откройте браузер
# http://localhost:8000
```

При первом запуске автоматически:
- Применяются миграции
- Загружаются тестовые данные (4 пользователя, 4 проекта)

### Тестовые пользователи

| Email | Пароль | Роль |
|-------|--------|------|
| `admin@tf.com` | `Test1234!` | Администратор |
| `ivan@example.com` | `Test1234!` | Пользователь |
| `anna@example.com` | `Test1234!` | Пользователь |
| `sergey@example.com` | `Test1234!` | Пользователь |

### Остановка

```bash
docker compose down          # остановить
docker compose down -v       # остановить + удалить данные БД
```

---

## Локальный запуск (без Docker)

### Требования
- Python 3.11+
- PostgreSQL (опционально, можно SQLite)

```bash
# Создать виртуальное окружение
python3 -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows

# Установить зависимости
pip install -r requirements.txt

# Применить миграции (SQLite по умолчанию)
python manage.py migrate

# Загрузить тестовые данные
python manage.py loaddata fixtures/initial_data.json

# Запустить сервер
python manage.py runserver
```

Откройте http://localhost:8000

### PostgreSQL локально

Установите переменные окружения перед запуском:

```bash
export POSTGRES_DB=teamfinder
export POSTGRES_USER=teamfinder
export POSTGRES_PASSWORD=teamfinder
export POSTGRES_HOST=localhost
export POSTGRES_PORT=5432
```

---

## Страницы проекта

| Страница | URL |
|----------|-----|
| Главная (список проектов) | `/` |
| Список пользователей | `/accounts/users/list/` |
| Избранное | `/favorites/` |
| Регистрация | `/accounts/register/` |
| Вход | `/accounts/login/` |
| Профиль пользователя | `/accounts/profile/<id>/` |
| Страница проекта | `/projects/<id>/` |
| Создать проект | `/projects/create/` |
| Смена пароля | `/accounts/change-password/` |
| Панель администратора | `/admin/` |

---

## Стек технологий

- **Backend:** Python 3.11, Django 4.2
- **БД:** PostgreSQL 15 (SQLite для локальной разработки)
- **Контейнеризация:** Docker, Docker Compose
- **Медиафайлы:** Pillow (аватары пользователей)
