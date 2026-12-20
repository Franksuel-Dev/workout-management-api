
from app.core.security import hash_generator
from app.models.user import User
from app.schemas.user import UserCreate
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import status, HTTPException

def create_user(db: Session, users_in: UserCreate):

    registration_user = db.query(User).filter(User.email==users_in.email).first()

    if registration_user:
        raise HTTPException(
            status_code= status.HTTP_409_CONFLICT,
            detail= "E-mail já está cadastrado."
        )

    password_hash = hash_generator(users_in.password)

    db_user = User(
        name = users_in.name,
        email = users_in.email,
        password_hash = password_hash
    )

    try:
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code= status.HTTP_409_CONFLICT,
            detail= "Erro de integridade: E-mail já cadastrado."
        )
    except Exception:
        db.rollback()
        raise