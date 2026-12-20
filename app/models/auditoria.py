from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Integer, String, Text

from app.core.database import Base


class LogAuditoria(Base):
    __tablename__ = "logs_auditoria"
    

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, nullable=True)
    acao = Column(String(100), nullable=False)
    entidade = Column(String(100), nullable=False)
    entidade_id = Column(Integer, nullable=True)
    detalhes = Column(Text, nullable=True)
    criado_em = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)