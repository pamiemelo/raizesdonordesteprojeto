from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.unidade import Unidade
from app.schemas.unidade import UnidadeCreate, UnidadeResponse

router = APIRouter(prefix="/unidades", tags=["Unidades"])


@router.post("/", response_model=UnidadeResponse, status_code=status.HTTP_201_CREATED)
def criar_unidade(unidade: UnidadeCreate, db: Session = Depends(get_db)):
    nova_unidade = Unidade(**unidade.model_dump())
    db.add(nova_unidade)
    db.commit()
    db.refresh(nova_unidade)
    return nova_unidade


@router.get("/", response_model=list[UnidadeResponse])
def listar_unidades(db: Session = Depends(get_db)):
    return db.query(Unidade).all()