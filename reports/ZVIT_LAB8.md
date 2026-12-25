# Лабораторна робота № 8. ORM. Зв'язки в SQLAlchemy

## Мета роботи
* Закріпити знання про створення та використання зв'язків між моделями в SQLAlchemy 2.0.
* Навчитися працювати з різними типами зв'язків (`One-to-Many`, `Many-to-Many`).
* Ознайомитися з операціями над пов'язаними об'єктами та оптимізацією завантаження зв'язків (`joinedload`, `selectinload`).

---

## Хід виконання роботи

### Пункти 1–4. Створення моделі `User`, зв'язок One-to-Many з `Post` та міграції

1. У файлі `app/models.py` створено модель `User` із полями `id`, `username`, `email`, `password` та двостороннім зв'язком `posts` (`cascade="all, delete-orphan"`).
2. Виконано першу міграцію для створення таблиці `users`:
   ```bash
   flask db init
   flask db migrate -m "Add User model"
   flask db upgrade
   ```
3. У моделі `Post` замінено текстове поле `author` на зовнішній ключ `user_id` (`ForeignKey("users.id")`) та зв'язок `user: Mapped["User"] = relationship(back_populates="posts")`.
4. Виконано повторну міграцію та перевірено стовпці таблиці `posts`:
   ```bash
   flask db migrate -m "Add user_id relationship to Post"
   flask db upgrade
   ```

---

### Пункти 5–7. Додавання користувачів та призначення авторів у `flask shell`

```python
from sqlalchemy import select
from app import db
from app.models import User, Post

user1 = User(username="user1", email="user1@ex.com", password="hashed_password_1")
user2 = User(username="user2", email="user2@ex.com", password="hashed_password_2")
db.session.add_all([user1, user2])
db.session.commit()

posts = db.session.scalars(select(Post)).all()
for i, post in enumerate(posts):
    post.user_id = 2 if i % 2 == 1 else 1
db.session.commit()

u2 = db.session.get(User, 2)
print(f"Пости користувача {u2.username} (id=2):", u2.posts)

u1 = db.session.get(User, 1)
print(f"Пости користувача {u1.username} (id=1):", u1.posts)
```

---

### Пункти 8–12. Реалізація зв'язку Many-to-Many (`Post` — `Tag`), форм та виводу тегів

* **Пункт 8:** У `PostForm` (`app/forms.py`) додано поле `author_id = SelectField("Author", coerce=int)`, варіанти якого завантажуються через синтаксис SQLAlchemy 2.0: `db.session.scalars(select(User).order_by(User.id)).all()`.
* **Пункт 9:** Реалізовано асоціативну таблицю `post_tags` та модель `Tag` у `app/models.py`. Виконано міграцію БД.
* **Пункт 10:** У `flask shell` додано теги (`LifeStyle`, `Tech`, `Art`, `Science`), прив'язано їх до постів методом `post.tags.append(tag)` та перевірено вибірки `post.tags` і `tag.posts`.
* **Пункт 11:** У `PostForm` додано поле `tags = SelectMultipleField("Tags", coerce=int)` та збереження вибраних тегів у маршруті `/add_post`.
* **Пункт 12:** У шаблоні `app/templates/post_detail.html` додано та стилізовано вивід тегів поста за допомогою CSS-класу `.tag-badge`.

---

### Пункт 13. Оптимізація завантаження авторів і тегів дописів

Для тестування підготовлено 5 дописів, 2 автори (`user1`, `user2`) та 4 теги, а в `app/__init__.py` увімкнено параметр `app.config["SQLALCHEMY_ECHO"] = True`.

#### 1. Варіант без `.options()` (проблема N+1 запитів)

```python
from sqlalchemy import select
from app import db
from app.models import Post

stmt = select(Post).order_by(Post.id.desc())
posts = db.session.scalars(stmt).all()
for post in posts:
    print(
        post.title,
        post.user.username,
        [tag.name for tag in post.tags],
    )
```

**Результат виконання:**
```text
Post 5 user1 ['LifeStyle', 'Science']
Post 4 user2 ['Science']
Post 3 user1 ['Tech']
Post 2 user2 ['LifeStyle', 'Tech']
Post 1 user1 ['LifeStyle', 'Tech', 'Art']
```

**SQL-журнал (`SQLALCHEMY_ECHO = True`):**
```sql
SELECT posts.id, posts.title, posts.content, posts.is_active, posts.publish_date, posts.category, posts.user_id
FROM posts ORDER BY posts.id DESC

SELECT users.id, users.username, users.email, users.password FROM users WHERE users.id = 1
SELECT users.id, users.username, users.email, users.password FROM users WHERE users.id = 2

SELECT tags.id, tags.name FROM tags JOIN post_tags ON tags.id = post_tags.tag_id WHERE 5 = post_tags.post_id
SELECT tags.id, tags.name FROM tags JOIN post_tags ON tags.id = post_tags.tag_id WHERE 4 = post_tags.post_id
SELECT tags.id, tags.name FROM tags JOIN post_tags ON tags.id = post_tags.tag_id WHERE 3 = post_tags.post_id
SELECT tags.id, tags.name FROM tags JOIN post_tags ON tags.id = post_tags.tag_id WHERE 2 = post_tags.post_id
SELECT tags.id, tags.name FROM tags JOIN post_tags ON tags.id = post_tags.tag_id WHERE 1 = post_tags.post_id
```
Усього виконано **8 SELECT-запитів**.

#### 2. Оптимізований варіант із `joinedload()` та `selectinload()`

```python
from sqlalchemy import select
from sqlalchemy.orm import joinedload, selectinload
from app import db
from app.models import Post

stmt = (
    select(Post)
    .options(
        joinedload(Post.user),
        selectinload(Post.tags),
    )
    .order_by(Post.id.desc())
)
posts = db.session.scalars(stmt).all()
for post in posts:
    print(
        post.title,
        post.user.username,
        [tag.name for tag in post.tags],
    )
```

**Результат виконання:**
```text
Post 5 user1 ['LifeStyle', 'Science']
Post 4 user2 ['Science']
Post 3 user1 ['Tech']
Post 2 user2 ['LifeStyle', 'Tech']
Post 1 user1 ['LifeStyle', 'Tech', 'Art']
```

**SQL-журнал (`SQLALCHEMY_ECHO = True`):**
```sql
SELECT posts.id, posts.title, posts.content, posts.is_active, posts.publish_date, posts.category, posts.user_id,
       users_1.id AS id_1, users_1.username, users_1.email, users_1.password
FROM posts
LEFT OUTER JOIN users AS users_1 ON users_1.id = posts.user_id
ORDER BY posts.id DESC

SELECT post_tags.post_id AS post_tags_post_id, tags.id AS tags_id, tags.name AS tags_name
FROM post_tags
JOIN tags ON tags.id = post_tags.tag_id
WHERE post_tags.post_id IN (5, 4, 3, 2, 1)
```
Усього виконано **2 SELECT-запити**.

#### 3. Порівняльна таблиця результатів

| Варіант запиту | Кількість дописів | Кількість SELECT |
| :--- | :---: | :---: |
| Без `.options()` | 5 | 8 |
| Із `joinedload()` та `selectinload()` | 5 | 2 |

**Висновок:** Комбінація `joinedload(Post.user)` (для зв'язку Many-to-One) та `selectinload(Post.tags)` (для зв'язку Many-to-Many) повністю усуває проблему N+1 запитів, зменшуючи кількість SQL-запитів `SELECT` із 8 до 2 фіксованих запитів.
