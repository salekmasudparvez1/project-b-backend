from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.config import Settings, get_settings
from app.db.session import get_session;




settings_dependency = Annotated[Settings, Depends(get_settings)]
db_dependency = Annotated[Session, Depends(get_session)]




