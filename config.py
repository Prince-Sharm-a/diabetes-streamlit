import os

class Config:
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY','your_secret_key')

    # Database Configuration
    USER = os.getenv('DB_USER', 'root')
    PASSWORD = os.getenv('DB_PASSWORD', '')
    HOST = os.getenv('DB_HOST', 'localhost')
    DB = os.getenv('DB_NAME', 'diabetes_prediction_db')
    SQLALCHEMY_DATABASE_URI = (f'''mysql+pymysql://{USER}:{PASSWORD}@{HOST}:3306/{DB}''')

    # Disable modification tracking (improve performance)
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Optional SqlAlchemy Settings
    SQLALCHEMY_ECHO = False  # Set to True to see SQL queries in the console

    # Upload Folder (for future use, if needed)
    UPLOAD_FOLDER = "uploads"

    # Maximum Upload Size (16 MB)
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024 