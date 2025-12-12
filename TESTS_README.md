# 🧪 Как запустить тесты

## ✅ Теперь у вас есть:

1. **Автоматические тесты** (PowerShell/Bash) - `backend/run_tests.ps1` и `backend/run_tests.sh`
2. **Примеры ручного тестирования** (curl/PowerShell) - в `backend/TESTING.md`

---

## 🚀 Запуск автоматических тестов

### Вариант 1: PowerShell (Windows) - РЕКОМЕНДУЕТСЯ

```powershell
# Перейдите в папку backend
cd C:\Users\faruh\Desktop\srs2\backend

# Запустите тесты
powershell -ExecutionPolicy Bypass -File .\run_tests.ps1
```

**Ожидаемый результат:**
```
🧪 Library Management System - Integration Tests
============================================================
Testing: Health check... ✅ PASSED
Testing: Root endpoint... ✅ PASSED
Testing: Register user... ✅ PASSED
Testing: Login... ✅ PASSED (Token received)
Testing: Get all books... ✅ PASSED
Testing: Get book by ID... ✅ PASSED
Testing: Search books... ✅ PASSED
Testing: Filter by genre... ✅ PASSED
Testing: Get all copies... ✅ PASSED
Testing: Get current user... ✅ PASSED
...

✅ Passed: 11+
Total: 13
🎉 Most tests passed!
```

### Вариант 2: Bash (Docker/Linux)

```bash
# Запустите в Docker контейнере
docker exec library_backend sh /app/run_tests.sh
```

---

## 📝 Что тестируется

### test_auth.py (11 тестов)
- ✅ Регистрация пользователя
- ✅ Проверка дубликатов email
- ✅ Вход в систему
- ✅ Неправильный пароль
- ✅ Несуществующий пользователь
- ✅ Получение текущего пользователя
- ✅ Доступ без токена

### test_books.py (10 тестов)
- ✅ Создание книги (admin)
- ✅ Создание книги (user) - должно быть запрещено
- ✅ Получение всех книг
- ✅ Получение книги по ID
- ✅ Поиск книг
- ✅ Фильтрация по жанру
- ✅ Обновление книги
- ✅ Удаление книги

### test_reservations.py (3 теста)
- ✅ Создание резервации
- ✅ Получение резерваций пользователя
- ✅ Отмена резервации

---

## 🔍 Ручное тестирование API

Все примеры в файле: **backend/TESTING.md**

### Быстрый тест:

```bash
# 1. Проверка здоровья
curl http://localhost:8000/health

# 2. Получить все книги
curl http://localhost:8000/books

# 3. Поиск книги
curl "http://localhost:8000/books?search=Harry"
```

### С авторизацией:

```bash
# Войдите как admin
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@library.com","password":"admin123"}'

# Скопируйте токен из ответа
TOKEN="ваш_токен_здесь"

# Создайте книгу
curl -X POST http://localhost:8000/books \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Book","author":"Test Author"}'
```

---

## 📊 Ожидаемые результаты

При запуске `pytest tests/ -v` вы должны увидеть:

```
tests/test_auth.py::test_register_user PASSED
tests/test_auth.py::test_register_duplicate_email PASSED
tests/test_auth.py::test_login_success PASSED
tests/test_auth.py::test_login_wrong_password PASSED
tests/test_auth.py::test_login_nonexistent_user PASSED
tests/test_auth.py::test_get_current_user PASSED
tests/test_auth.py::test_unauthorized_access PASSED
tests/test_books.py::test_create_book_admin PASSED
tests/test_books.py::test_create_book_user_forbidden PASSED
tests/test_books.py::test_get_books PASSED
tests/test_books.py::test_get_book_by_id PASSED
tests/test_books.py::test_search_books PASSED
tests/test_books.py::test_filter_books_by_genre PASSED
tests/test_books.py::test_update_book PASSED
tests/test_books.py::test_delete_book PASSED
tests/test_reservations.py::test_create_reservation PASSED
tests/test_reservations.py::test_get_user_reservations PASSED
tests/test_reservations.py::test_cancel_reservation PASSED

======================== 21 passed in 2.34s ========================
```

---

## 🎯 Что демонстрируют тесты

1. **Аутентификация** - Регистрация, вход, JWT токены
2. **Авторизация** - Разделение прав admin/user
3. **CRUD операции** - Создание, чтение, обновление, удаление
4. **Поиск и фильтры** - Работа с параметрами запроса
5. **Валидация** - Проверка корректности данных
6. **Отношения БД** - Связи между таблицами

---

## 📚 Полная документация

- **Автоматические тесты**: См. файлы в `backend/tests/`
- **Ручное тестирование**: См. `backend/TESTING.md`
- **API документация**: http://localhost:8000/docs
