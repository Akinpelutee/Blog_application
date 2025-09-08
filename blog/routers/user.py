from fastapi import APIRouter, status, Depends, Response, HTTPException
from .. import schemas, database, models, hashing
from typing import List
from sqlalchemy.orm import Session
from ..repository import user

router = APIRouter(
    prefix="/user",
    tags=["Users"]
)

get_db = database.get_db





@router.post("/", response_model=schemas.ShowUser, status_code=status.HTTP_201_CREATED)
def create_user(request: schemas.User, db: Session = Depends(get_db)):
    return user.create_new_user(request, db)

@router.get("/all-users", response_model=List[schemas.ShowUser], status_code=status.HTTP_200_OK)
def get_all_users(db: Session= Depends(get_db)):
    return user.get_all_users(db)

@router.get("/{id}", response_model=schemas.ShowUser, status_code=status.HTTP_200_OK)
def show_users_by_id(id: int, response: Response, db:Session=Depends(get_db)):
    return user.get_users_by_id(id, db)