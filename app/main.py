from fastapi import FastAPI

from app.routers.ecosig import router as ecosig_router

app = FastAPI(
    title="Connta API",
    description="API para integração do Google Sheets com Power BI",
    version="1.0.0"
)

app.include_router(ecosig_router)
print("ROUTER ECOSIG CARREGADO")
@app.get("/")
def home():
    return {
        "status": "API funcionando 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "online"
    }
