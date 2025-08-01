from sqlalchemy.orm import Session
from app import models, schemas


# 🔍 Listar todos os produtos
def get_produtos(db: Session):
    return db.query(models.Produto).all()


# 🔍 Buscar produto por ID
def get_produto(db: Session, produto_id: int):
    return db.query(models.Produto).filter(models.Produto.id == produto_id).first()


# ➕ Criar novo produto
def create_produto(db: Session, produto: schemas.ProdutoCreate):
    db_produto = models.Produto(**produto.dict())
    db.add(db_produto)
    db.commit()
    db.refresh(db_produto)
    return db_produto


# ✏️ Atualizar produto existente
def update_produto(db: Session, produto_id: int, dados: schemas.ProdutoCreate):
    db_produto = get_produto(db, produto_id)
    if db_produto is None:
        return None
    for key, value in dados.dict().items():
        setattr(db_produto, key, value)
    db.commit()
    db.refresh(db_produto)
    return db_produto


# ❌ Deletar produto
def delete_produto(db: Session, produto_id: int):
    db_produto = get_produto(db, produto_id)
    if db_produto is None:
        return None
    db.delete(db_produto)
    db.commit()
    return db_produto

