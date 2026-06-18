from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from fastapi import FastAPI
from app.routers import animal_router

from app.schemas.domain import AnimalCreate, AnimalResponse, AnimalUpdate
from app.services import animal_service
from app.core.dependencies import get_db

# criado o router específico para animais
router = APIRouter(prefix="/animais", tags=["Animais"])

app = FastAPI(
    title="API Clínica Veterinária",
    description="Sistema de gerenciamento de atendimentos e internações"
)
app.include_router(animal_router.router)

@app.get("/")
def rota_inicial() -> dict:
    return {"mensagem": "Servidor da Clínica Veterinária está online e em funcionamento!"}

# Rota POST para CADASTRAR 
@router.post("/", response_model=AnimalResponse, status_code=201)
def cadastrar_animal(animal: AnimalCreate, db: Session = Depends(get_db)):
    return animal_service.criar_animal(db, animal)

# Rota GET para LISTAR
@router.get("/", response_model=List[AnimalResponse])
def buscar_todos_animais(db: Session = Depends(get_db)):
    return animal_service.listar_animais(db)

# Rota PUT para ATUALIZAR
@router.put("/{animal_id}", response_model=AnimalResponse)
def atualizar_animal(animal_id: UUID, animal: AnimalUpdate, db: Session = Depends(get_db)):
    animal_atualizado = animal_service.atualizar_animal(db, animal_id, animal)
    if not animal_atualizado:
        # Se o service retornar None, significa que o ID passado não existe no banco
        raise HTTPException(status_code=404, detail="Animal não encontrado.")
    return animal_atualizado

# Rota DELETE para DELETAR
@router.delete("/{animal_id}", status_code=204)
def deletar_animal(animal_id: UUID, db: Session = Depends(get_db)):
    sucesso = animal_service.deletar_animal(db, animal_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Animal não encontrado.")
    return None # O status 204 significa "Foi apagado, nada mais pra ser exibido aqui"