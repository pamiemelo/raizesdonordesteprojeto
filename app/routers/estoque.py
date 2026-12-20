from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.estoque import Estoque
from app.models.produto import Produto
from app.models.unidade import Unidade
from app.schemas.estoque import EstoqueCreate, EstoqueResponse

router = APIRouter(prefix="/estoque", tags=["Estoque"])


@router.post("/", response_model=EstoqueResponse, status_code=status.HTTP_201_CREATED)
def criar_estoque(dados: EstoqueCreate, db: Session = Depends(get_db)):
    unidade = db.query(Unidade).filter(Unidade.id == dados.unidade_id).first()
    if not unidade:
        raise HTTPException(status_code=404, detail="Unidade não encontrada")

    produto = db.query(Produto).filter(Produto.id == dados.produto_id).first()
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    novo_estoque = Estoque(**dados.model_dump())
    db.add(novo_estoque)
    db.commit()
    db.refresh(novo_estoque)
    return novo_estoque


@router.get("/", response_model=list[EstoqueResponse])
def listar_estoque(db: Session = Depends(get_db)):
    return db.query(Estoque).all()
    