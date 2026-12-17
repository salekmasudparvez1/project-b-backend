from fastapi import APIRouter

auth_router = APIRouter()


@auth_router.get('/')
def get_all_user():
    return {'users':"loading"}
