from sqlalchemy import Column, Integer, String
from app.core.database import Base


class Unidade(Base):
    __tablename__ = "unidades"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(120), nullable=False)
    cidade = Column(String(100), nullable=False)
    endereco = Column(String(255), nullable=False)