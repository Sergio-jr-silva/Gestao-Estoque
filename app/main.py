from fastapi import FastAPI
from app.routes import produtos

app = FastAPI()
app.include_router(produtos.router)
 
