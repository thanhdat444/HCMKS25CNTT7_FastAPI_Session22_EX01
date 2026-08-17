from fastapi import FastAPI
from app.db.database import *
import app.models.user
import app.routers.user as user

Base.metadata.create_all(bind = engine)

app = FastAPI(
    title="Manager Devconnet"
)

app.include_router(user.router)

@app.get("/")
def get_root():
    return {
        "message": "Sever đang được kết nối"
    }