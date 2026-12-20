from pydantic import BaseModel, ConfigDict


class UnidadeBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    nome: str
    cidade: str
    endereco: str


class UnidadeCreate(UnidadeBase):
    pass


class UnidadeResponse(UnidadeBase):
    id: int