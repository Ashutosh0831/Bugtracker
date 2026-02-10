from fastapi import FastAPI
from app.db.session import engine
from app.db.base import Base
from app.model import user
from app.api import auth, project
from fastapi.middleware.cors import CORSMiddleware




app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins =["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)



app.include_router(auth.router)
app.include_router(project.router)
