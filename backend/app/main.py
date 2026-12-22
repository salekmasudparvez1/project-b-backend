from fastapi import FastAPI, Request


from app.core.config import settings
from app.db.session import engine
from app.db.base import Base

from app.modules.auth.routes import auth_router
Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(auth_router,tags=['Auth'],prefix='/auth')





@app.get("/")

def server_is_running(request: Request)-> dict[str, str]:
    port = request.url.port
    return {
        "message": f"Server is running on {port }",
        "app_name": settings.APP_NAME,
        "environment": settings.ENVIRONMENT,
        
        }