from fastapi import FastAPI
from app.routers import animal_router # Importamos o roteador que criamos

app = FastAPI(
    title="API Clínica Veterinária",
    description="Sistema de gerenciamento de atendimentos e internações"
)

app.include_router(animal_router.router)

@app.get("/")
def rota_inicial() -> dict:
    return {"mensagem": "Servidor da Clínica Veterinária está online e rodando no Docker!"}