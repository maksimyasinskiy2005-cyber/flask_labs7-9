"""
Команди для виконання у flask shell (Пункти 4, 5-7, 10, 13 Лабораторної роботи №8).
Запуск: flask shell
"""

def check_posts_columns():
    from sqlalchemy import inspect
    from app import db

    inspector = inspect(db.engine)
    cols = [col["name"] for col in inspector.get_columns("posts")]
    print("Стовпці таблиці posts:", cols)


def run_items_5_to_7():
    from sqlalchemy import select
    from app import db
    from app.models import User, Post

    if not db.session.scalar(select(User).where(User.username == "user1")):
        u1 = User(username="user1", email="user1@ex.com", password="hashed_password_1")
        u2 = User(username="user2", email="user2@ex.com", password="hashed_password_2")
        db.session.add_all([u1, u2])
        db.session.commit()

    u1 = db.session.scalar(select(User).where(User.username == "user1"))
    u2 = db.session.scalar(select(User).where(User.username == "user2"))

    posts = db.session.scalars(select(Post)).all()
    if not posts:
        posts = [
            Post(title="Post 1", content="Content 1", category="Tech", user_id=u1.id),
            Post(title="Post 2", content="Content 2", category="Art", user_id=u1.id),
            Post(title="Post 3", content="Content 3", category="Science", user_id=u1.id),
            Post(title="Post 4", content="Content 4", category="LifeStyle", user_id=u1.id),
            Post(title="Post 5", content="Content 5", category="Tech", user_id=u1.id),
        ]
        db.session.add_all(posts)
        db.session.commit()

    for i, post in enumerate(posts):
        post.user_id = 2 if i % 2 == 1 else 1
    db.session.commit()

    user_2 = db.session.get(User, 2)
    print(f"Пости користувача {user_2.username} (id=2):", user_2.posts)

    user_1 = db.session.get(User, 1)
    print(f"Пости користувача {user_1.username} (id=1):", user_1.posts)


def run_item_10():
    from sqlalchemy import select
    from app import db
    from app.models import Post, Tag

    tag_names = ["LifeStyle", "Tech", "Art", "Science"]
    tags = {}
    for name in tag_names:
        tag = db.session.scalar(select(Tag).where(Tag.name == name))
        if not tag:
            tag = Tag(name=name)
            db.session.add(tag)
        tags[name] = tag
    db.session.commit()

    posts = db.session.scalars(select(Post).order_by(Post.id)).all()
    if len(posts) >= 5:
        for t in [tags["LifeStyle"], tags["Tech"], tags["Art"]]:
            if t not in posts[0].tags:
                posts[0].tags.append(t)
        for t in [tags["LifeStyle"], tags["Tech"]]:
            if t not in posts[1].tags:
                posts[1].tags.append(t)
        if tags["Tech"] not in posts[2].tags:
            posts[2].tags.append(tags["Tech"])
        if tags["Science"] not in posts[3].tags:
            posts[3].tags.append(tags["Science"])
        for t in [tags["LifeStyle"], tags["Science"]]:
            if t not in posts[4].tags:
                posts[4].tags.append(t)
        db.session.commit()

    first_post = posts[0]
    print(f"Усі теги поста '{first_post.title}':", [t.name for t in first_post.tags])

    tech_tag = tags["Tech"]
    print(f"Усі пости для тегу '{tech_tag.name}':", [p.title for p in tech_tag.posts])


def test_n_plus_1():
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


def test_optimized():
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
