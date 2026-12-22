import uuid

from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User


def get_current_user(
    x_user_id: uuid.UUID = Header(),
    db: Session = Depends(get_db),
) -> User:
    current_user = db.query(User).filter(User.id == x_user_id).first()

    if not current_user:
        raise HTTPException(status_code=401, detail="User not found")

    return current_user


def require_admin(user: User = Depends(get_current_user)) -> User:

    if not user.is_admin:
        raise HTTPException(status_code=403, detail="User not admin")

    return user
