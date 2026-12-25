# Лабораторна робота «Зв'язки. Міграції»

Готовий проєкт Flask + SQLAlchemy + Flask-Migrate із налаштованим `naming_convention`, файлами міграцій у `migrations/versions/` та синхронізованою базою даних `instance/data.sqlite`.

## Швидкий запуск

1. Створіть та активуйте віртуальне середовище:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```

2. Встановіть залежності:
   ```bash
   pip install -r requirements.txt
   ```

3. Перевірте стан міграцій та історію (для скріншоту у звіт):
   ```bash
   flask --app run db check
   flask --app run db current
   flask --app run db history
   ```

## Що додати до звіту (3 скріншоти)
1. **Схема таблиць БД** (`alembic_version`, `categories`, `products` у SQLite Viewer / DB Browser).
2. **Остаточні дані у таблицях** `categories` (4 записи) та `products` (8 записів).
3. **Вивід терміналу** після виконання команди `flask --app run db history`.

## Створення бази та запуск

```bash
flask --app run db upgrade
flask --app run db check
python run.py
```
Відкрити http://127.0.0.1:5000/. База створюється міграціями; локальний SQLite не відстежується Git.

## Один репозиторій для всіх робіт

Поточна гілка — `lab7`. Створіть один порожній репозиторій GitHub (без README), потім:

```bash
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git push -u origin main
git push -u origin lab7
```

Наступну роботу починайте тільки після завершення попередньої:

```bash
git switch lab7
git switch -c lab8
# внесіть зміни, git add ., git commit -m "Lab 8"
git push -u origin lab8
```
Для lab9 аналогічно: `git switch lab8`, `git switch -c lab9`.
Номери lab8 і lab9 припускають, що наступні завдання мають саме ці номери.

## Lab 8
ORM blog: `/`; Lab 7 catalog: `/catalog/`. Run `flask --app run db upgrade` before starting. The migration chain retains Lab 7 tables and adds blog tables. Reports are in `reports/`.

## Lab 9
Authentication extends Lab 8 without removing the catalog or migration history. Run `flask --app run db upgrade`, then `python run.py`. Register a new user for authentication; Lab 8 placeholder passwords are not valid login credentials. Run `python -m pytest` for authentication tests.

## GitHub
Create one empty repository, then run `git remote add origin YOUR_URL` and `git push -u origin --all`. Branches: main, lab7, lab8, lab9. Switch with `git switch lab7` (or lab8/lab9). Use a separate database backup when switching backward; newer schemas are not automatically downgraded. For a fresh database remove the local instance database only if its data is disposable.
