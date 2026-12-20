from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Integer, String
from app.core.database import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(120), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    senha_hash = Column(String(255), nullable=False)
    perfil = Column(String(30), nullable=False, default="cliente")
    consentimento_lgpd = Column(Boolean, nullable=False, default=False)
    criado_em = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))