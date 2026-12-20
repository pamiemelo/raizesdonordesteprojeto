from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String
from app.core.database import Base


class PagamentoMock(Base):
    __tablename__ = "pagamentos_mock"

    id = Column(Integer, primary_key=True, index=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"), nullable=False)
    metodo = Column(String(30), nullable=False)  # PIX, CARTAO, DINHEIRO
    status = Column(String(30), nullable=False, default="aprovado")
    valor = Column(Float, nullable=False)
    processado_em = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))