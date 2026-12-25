from datetime import datetime as dt
from flask_wtf import FlaskForm
from sqlalchemy import select
from wtforms import (
    StringField,
    TextAreaField,
    BooleanField,
    DateTimeLocalField,
    SelectField,
    SelectMultipleField,
    SubmitField,
)
from wtforms.validators import DataRequired, Length
from app import db
from app.models import User, Tag

CATEGORIES = [
    ("Tech", "Tech"),
    ("Art", "Art"),
    ("Science", "Science"),
    ("LifeStyle", "LifeStyle"),
]


class PostForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired(), Length(min=2)])
    content = TextAreaField(
        "Content",
        render_kw={"rows": 5, "cols": 40},
        validators=[DataRequired()],
    )
    is_active = BooleanField("Is this post active?", default=True)
    publish_date = DateTimeLocalField(
        "Publish Date",
        format="%Y-%m-%dT%H:%M",
        default=dt.now,
    )
    category = SelectField("Category", choices=CATEGORIES, validators=[DataRequired()])
    # Пункт 8: Вибір автора із БД
    author_id = SelectField("Author", coerce=int, validators=[DataRequired()])
    # Пункт 11: Множинний вибір тегів із БД
    tags = SelectMultipleField("Tags", coerce=int)
    submit = SubmitField("Add Post")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Синтаксис SQLAlchemy 2.0 для отримання авторів та тегів
        self.author_id.choices = [
            (u.id, u.username)
            for u in db.session.scalars(select(User).order_by(User.id)).all()
        ]
        self.tags.choices = [
            (t.id, t.name)
            for t in db.session.scalars(select(Tag).order_by(Tag.name)).all()
        ]
