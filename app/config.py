import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFIFCATIONS = False
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY')