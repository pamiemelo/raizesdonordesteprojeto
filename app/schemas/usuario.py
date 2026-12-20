from datetime import datetime
from pydantic import BaseModel, ConfigDict


class UsuarioCreate(BaseModel):
    nome: str
    email: str
    senha: str
    perfil: str = "cliente"
    consentimento_lgpd: bool = False


class UsuarioResponse(BaseModel):
    id: int
    nome: str
    email: str
    perfil: str
    consentimento_lgpd: bool
    criado_em: datetime

    model_config = ConfigDict(from_attributes=True)