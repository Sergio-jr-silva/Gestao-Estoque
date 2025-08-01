from pydantic import BaseModel

class ProdutoBase(BaseModel):
    nome: str
    descricao: str
    quantidade: int

class ProdutoCreate(ProdutoBase):
    pass

class ProdutoOut(ProdutoBase):
    id: int
    class Config:
        orm_mode = True
 
