from datetime import datetime
from pydantic import BaseModel, ConfigDict


class PagamentoCreate(BaseModel):
    pedido_id: int
    metodo: str
    valor: float


class PagamentoResponse(BaseModel):
    id: int
    pedido_id: int
    metodo: str
    status: str
    valor: float
    processado_em: datetime

    model_config = ConfigDict(from_attributes=True)