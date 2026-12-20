from fastapi import FastAPI
from app.core.database import Base, engine
from app.models import estoque, pagamento, pedido, produto, unidade, usuario
from app.routers import estoque, pagamentos, pedidos, produtos, unidade, usuarios
from app.models import auditoria

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Raízes do Nordeste API", version="0.1.0")

app.include_router(produtos.router)
app.include_router(unidade.router)
app.include_router(estoque.router)
app.include_router(usuarios.router)
app.include_router(pedidos.router)
app.include_router(pagamentos.router)

@app.get("/")
def healthcheck():
    return {"status": "ok", "projeto": "Raízes do Nordeste"}