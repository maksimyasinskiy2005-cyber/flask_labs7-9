# Лабораторні роботи №7–9

## Гілки репозиторію

- lab7 — Зв'язки та міграції
- lab8 — SQLAlchemy ORM
- lab9 — Реєстрація та авторизація

## Створення віртуального середовища

```powershell
python -m venv .venv
.venv\Scripts\activate
```

## Лабораторна робота №7

```powershell
git switch lab7
python -m pip install -r requirements.txt
python -m flask --app run db upgrade
python -m flask --app run db current
python -m flask --app run db history
python run.py
```

http://127.0.0.1:5000/

## Лабораторна робота №8

```powershell
git switch lab8
python -m pip install -r requirements.txt
python -m flask --app run db upgrade
python run.py
```

http://127.0.0.1:5000/

## Лабораторна робота №9

```powershell
git switch lab9
python -m pip install -r requirements.txt
python -m flask --app run db upgrade
python run.py
```

http://127.0.0.1:5000/

## Тестування лабораторної роботи №9

```powershell
python -m pytest
```

## Перегляд гілок та історії комітів

```powershell
git branch
git log --oneline --graph --all
```

## Зупинка сервера

Ctrl+C