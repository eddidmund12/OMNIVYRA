from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from supabase import create_client, Client
import os


db=SQLAlchemy()
migrate=Migrate()
bcrypt=Bcrypt()
jwt=JWTManager()
cors=CORS()

supabase: Client | None=None
def init_supabase(app):
    global supabase

    url= app.config["SUPABASE_URL"]
    key = app.config["SUPABASE_KEY"]
    
    supabase= create_client(url, key)
