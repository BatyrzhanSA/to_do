# To-Do Project (Django)

Простое To-Do приложение на Django для управления задачами.

## Функции
- Просмотр списка задач
- Сортировка задач:
  - `?sort=new` — сначала новые
  - `?sort=old` — сначала старые
- Пагинация (по 5 задач на страницу): `?page=2`, `?page=3`, ...
- CRUD задач:
  - Создание задачи (title, description)
  - Просмотр одной задачи
  - Редактирование задачи (включая completed)
  - Удаление задачи
- Переключение статуса выполнения (toggle completed)

## Стек
- Python
- Django
- SQLite (по умолчанию)

## Установка и запуск
Создай и активируй виртуальное окружение:
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
