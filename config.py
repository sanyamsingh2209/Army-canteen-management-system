import os

# ----------------------------
# Base Directory
# ----------------------------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Ensure 'database' folder exists
db_folder = os.path.join(BASE_DIR, "database")
os.makedirs(db_folder, exist_ok=True)

# ----------------------------
# Flask Configuration
# ----------------------------
class Config:
    # Secret key for sessions and CSRF protection
    SECRET_KEY = "army_canteen_secret_key"

    # Database configuration (SQLite)
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(db_folder, 'canteen_data.db')
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False  # Disable Flask-SQLAlchemy event system

    # Optional: Pagination settings
    ITEMS_PER_PAGE = 10

# ----------------------------
# You can extend this for development/production
# ----------------------------
class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False
