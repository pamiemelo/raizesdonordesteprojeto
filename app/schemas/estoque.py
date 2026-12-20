from pydantic import BaseModel, ConfigDict


class EstoqueBase(BaseModel):
    unidade_id: int
    produto_id: int
    quantidade: int = 0


class EstoqueCreate(EstoqueBase):
    pass


class EstoqueResponse(EstoqueBase):
    id: int

    model_config = ConfigDict(from_attributes=True)