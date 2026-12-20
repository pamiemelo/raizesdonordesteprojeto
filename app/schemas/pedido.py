from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ItemPedidoCreate(BaseModel):
    produto_id: int
    quantidade: int = 1
    preco_unitario: float


class PedidoCreate(BaseModel):
    usuario_id: int
    unidade_id: int
    canal: str
    itens: list[ItemPedidoCreate] = []


class PedidoResponse(BaseModel):
    id: int
    usuario_id: int
    unidade_id: int
    canal: str
    status: str
    valor_total: float
    criado_em: datetime

    model_config = ConfigDict(from_attributes=True)