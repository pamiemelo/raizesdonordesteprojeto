from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.pagamento import PagamentoMock
from app.models.pedido import Pedido
from app.schemas.pagamento import PagamentoCreate, PagamentoResponse
from app.services.auditoria import registrar_log

router = APIRouter(prefix="/pagamentos", tags=["Pagamentos"])


@router.post("/", response_model=PagamentoResponse, status_code=status.HTTP_201_CREATED)
def criar_pagamento(dados: PagamentoCreate, db: Session = Depends(get_db)):
    pedido = db.query(Pedido).filter(Pedido.id == dados.pedido_id).first()
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    if pedido.status == "pago":
        raise HTTPException(status_code=400, detail="Pedido já está pago")

    novo_pagamento = PagamentoMock(
        pedido_id=dados.pedido_id,
        metodo=dados.metodo.upper(),
        status="aprovado",
        valor=dados.valor,
        processado_em=datetime.now(timezone.utc),
    )
    pedido.status = "pago"

    db.add(novo_pagamento)
    registrar_log(
        db=db,
        acao="PAGAMENTO_CRIADO",
        entidade="pedido",
        entidade_id=pedido.id,
        usuario_id=pedido.usuario_id,
        detalhes=f"Pagamento {novo_pagamento.metodo} no valor de {novo_pagamento.valor}; pedido marcado como pago",
    )
    db.commit()
    db.refresh(novo_pagamento)
    return novo_pagamento


@router.get("/", response_model=list[PagamentoResponse])
def listar_pagamentos(db: Session = Depends(get_db)):
    return db.query(PagamentoMock).all()