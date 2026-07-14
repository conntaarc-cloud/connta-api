import gspread
from google.oauth2.service_account import Credentials

from app.config import (
    GOOGLE_CREDENTIALS,
    GOOGLE_SHEET_ID,
    GOOGLE_SHEET_NAME,
)

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets.readonly"
]


def ler_planilha():
    print("=" * 60)
    print("NOVO SHEETS_SERVICE EXECUTANDO")
    print("=" * 60)

    credentials = Credentials.from_service_account_file(
        GOOGLE_CREDENTIALS,
        scopes=SCOPES
    )

    client = gspread.authorize(credentials)

    print(f"ID DA PLANILHA: {GOOGLE_SHEET_ID}")
    print(f"ABA: {GOOGLE_SHEET_NAME}")

    spreadsheet = client.open_by_key(GOOGLE_SHEET_ID)

    worksheet = spreadsheet.worksheet(GOOGLE_SHEET_NAME)

    print("Cabeçalho encontrado:")
    print(worksheet.row_values(1))

    valores = worksheet.get_all_values()

    if not valores:
        return []

    cabecalho = valores[0]
    linhas = valores[1:]

    # Corrige cabeçalhos vazios e duplicados
    cabecalho_corrigido = []
    nomes_utilizados = set()

    for i, coluna in enumerate(cabecalho):
        coluna = coluna.strip()

        if not coluna:
            coluna = f"COLUNA_{i}"

        nome_base = coluna
        contador = 1

        while coluna in nomes_utilizados:
            coluna = f"{nome_base}_{contador}"
            contador += 1

        nomes_utilizados.add(coluna)
        cabecalho_corrigido.append(coluna)

    dados = []

    for linha in linhas:
        while len(linha) < len(cabecalho_corrigido):
            linha.append("")

        registro = dict(zip(cabecalho_corrigido, linha))
        dados.append(registro)

    print(f"Total de registros: {len(dados)}")

    return dados