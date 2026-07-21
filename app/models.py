from . import db
from flask_login import UserMixin


class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    fullname = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    password = db.Column(db.String(255), nullable=False)

    college = db.Column(db.String(150))

    course = db.Column(db.String(100))

    year = db.Column(db.String(20))

    def __repr__(self):
        return f"<User {self.email}>"