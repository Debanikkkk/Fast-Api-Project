from services.user_service import UserService
from schemas.user_schema import CreateUserSchema
from sqlalchemy.orm import Session

from core.database import get_db
from fastapi import APIRouter
from fastapi import Depends


router=APIRouter(
    prefix="/users",
    tags=["Users"]
)

user_service=UserService()

@router.post("/")
def create_user(body: CreateUserSchema, db: Session=Depends(get_db)):
    return user_service.create_user(
        db, body
    )