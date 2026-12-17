from fastapi import APIRouter
from app.modules.auth import models
from app.db.deps import db_dependency
auth_router = APIRouter()


@auth_router.get('/')
def get_all_user(db:db_dependency):
    return db.query(models.Users).all()
