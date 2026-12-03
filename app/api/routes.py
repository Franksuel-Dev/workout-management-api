
from fastapi import APIRouter, status , Depends
from app.schemas.user import UserCreate,UserRead
from app.database.session import get_db
from app.services.user_service import create_user
from sqlalchemy.orm import Session

#define que a classe APIRouter foi atribuida a variavel router
router = APIRouter()

@router.get("/health", status_code=status.HTTP_200_OK)
def saude():
    return {"menssagem": "API rodando com sucesso"}



@router.post("/users", status_code=status.HTTP_201_CREATED, response_model= UserRead)
def create_user_route(user: UserCreate, db: Session = Depends(get_db)):

    return create_user(db, user)