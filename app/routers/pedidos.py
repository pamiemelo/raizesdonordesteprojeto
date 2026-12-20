from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.estoque import Estoque
from app.models.pedido import ItemPedido, Pedido
from app.models.produto import Produto
from app.models.unidade import Unidade
from app.models.usuario import Usuario
from app.schemas.pedido import PedidoCreate, PedidoResponse

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])


@router.post("/", response_model=PedidoResponse, status_code=status.HTTP_201_CREATED)
def criar_pedido(dados: PedidoCreate, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter(Usuario.id == dados.usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    unidade = db.query(Unidade).filter(Unidade.id == dados.unidade_id).first()
    if not unidade:
        raise HTTPException(status_code=404, detail="Unidade não encontrada")

    valor_total = 0.0
    itens_para_salvar = []
    estoques_para_atualizar = []

    for item in dados.itens:
        produto = db.query(Produto).filter(Produto.id == item.produto_id).first()
        if not produto:
            raise HTTPException(
                status_code=404,
                detail=f"Produto {item.produto_id} não encontrado",
            )

        estoque = (
            db.query(Estoque)
            .filter(
                Estoque.unidade_id == dados.unidade_id,
                Estoque.produto_id == item.produto_id,
            )
            .first()
        )
        if not estoque:
            raise HTTPException(
                status_code=404,
                detail=f"Estoque não encontrado para o produto {item.produto_id} na unidade {dados.unidade_id}",
            )
        if estoque.quantidade < item.quantidade:
            raise HTTPException(
                status_code=400,
                detail=f"Estoque insuficiente para o produto {item.produto_id} (disponível: {estoque.quantidade})",
            )

        estoque.quantidade -= item.quantidade
        estoques_para_atualizar.append(estoque)

        subtotal = item.quantidade * item.preco_unitario
        valor_total += subtotal
        itens_para_salvar.append(
            ItemPedido(
                produto_id=item.produto_id,
                quantidade=item.quantidade,
                preco_unitario=item.preco_unitario,
            )
        )

    novo_pedido = Pedido(
        usuario_id=dados.usuario_id,
        unidade_id=dados.unidade_id,
        canal=dados.canal,
        status="aberto",
        valor_total=valor_total,
        criado_em=datetime.now(timezone.utc),
    )
    db.add(novo_pedido)
    db.flush()

    for item_model in itens_para_salvar:
        item_model.pedido_id = novo_pedido.id
        db.add(item_model)

    for estoque_model in estoques_para_atualizar:
        db.add(estoque_model)

    db.commit()
    db.refresh(novo_pedido)

    return novo_pedido


@router.get("/", response_model=list[PedidoResponse])
def listar_pedidos(db: Session = Depends(get_db)):
    return db.query(Pedido).all()