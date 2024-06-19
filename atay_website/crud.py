
from sqlalchemy.orm import Session
import jwt

from typing import Any
from uuid import uuid4 as rnd_id_generator

from atay_website.models import models
from atay_website.models import User, CardStatus, Structure, Compliment

def get_user(db: Session, user_id: int) -> User:
    return db.query(User).filter(User.id == user_id).first()

def get_user_by_email(db: Session, email: str) -> User:
    return db.query(User).filter(User.email == str(email)).first()

def get_users(db: Session, skip: int = 0, limit: int = 100) -> list[User]:
    return db.query(User).offset(skip).limit(limit).all()

def create_compliment(db: Session, user_id: int, compliment: dict[str, Any]) -> Compliment:
    _compliment = Compliment().from_dict(compliment, user_id)

    db.add(_compliment)
    db.commit()
    db.refresh(_compliment)

    return _compliment
