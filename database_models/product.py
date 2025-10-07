# database_models/product.py

from . import db

class Product(db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    market_price = db.Column(db.Float)
    canteen_price = db.Column(db.Float)
    stock = db.Column(db.Integer)
    max_per_user = db.Column(db.Integer)
