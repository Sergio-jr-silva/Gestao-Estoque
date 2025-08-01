from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app import crud, schemas
from app.database import get_db

router = APIRouter()

@router.get("/produtos", response_model=List[schemas.ProdutoOut])
def listar_produtos(db: Session = Depends(get_db)):
    return crud.get_produtos(db)
