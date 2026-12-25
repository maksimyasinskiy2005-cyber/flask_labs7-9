from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)
migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "dev-secret-key-lab8"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.sqlite"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    # Пункт 13: Увімкнення журналювання SQL-запитів (встановіть True для перевірки)
    app.config["SQLALCHEMY_ECHO"] = True

    db.init_app(app)
    migrate.init_app(app, db)

    from app.routes import post_bp
    app.register_blueprint(post_bp)
    from app.views import main_bp
    from app.products import products_bp
    app.register_blueprint(main_bp, url_prefix="/catalog")
    app.register_blueprint(products_bp)

    return app
