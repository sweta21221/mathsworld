import os

class Config:
    SECRET_KEY = "mathsworld_secret_key"

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "instance", "mathsworld.db")

    SQLALCHEMY_TRACK_MODIFICATIONS = False