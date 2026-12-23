from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.config import Settings, get_settings
from app.db.session import get_current_user, get_session


settings_dependency = Annotated[Settings, Depends(get_settings)]
db_dependency = Annotated[Session, Depends(get_session)]
user_dependency = Annotated[dict[str, str], Depends(get_current_user)]


