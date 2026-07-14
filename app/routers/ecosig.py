from fastapi import APIRouter

from app.services.sheets_service import ler_planilha

router = APIRouter()


@router.get("/ecosig")
def ecosig():
    dados = ler_planilha()
    return dados