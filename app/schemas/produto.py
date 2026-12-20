from pydantic import BaseModel, ConfigDict, Field


class ProdutoBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    nome: str
    descricao: str
    preco: float = Field(..., gt=0, description="Preço deve ser maior que zero")
    categoria: str


class ProdutoCreate(ProdutoBase):
    pass


class ProdutoResponse(ProdutoBase):
    id: int