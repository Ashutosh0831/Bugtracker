from dotenv import load_dotenv
import os
import secrets

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

token = secrets.token_hex(32)

JWT_SECRET = "token"
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTE = 60