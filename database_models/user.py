# database_models/user.py

from . import db
from flask_login import UserMixin

class User(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True)
    password = db.Column(db.String(100))
    role = db.Column(db.String(10), default="user")  # 'user' or 'admin'
    monthly_limit = db.Column(db.Float, default=8000)
    spent_this_month = db.Column(db.Float, default=0)
