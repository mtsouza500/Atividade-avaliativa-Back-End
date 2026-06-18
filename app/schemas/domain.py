from pydantic import BaseModel, field_validator
from typing import Optional
from uuid import UUID

# o schema de entrada é usado quando o usuário envia dados no POST para criar um animal
class AnimalCreate(BaseModel):
    tutor_id: UUID
    nome: str
    especie: str
    peso_kg: float
    doencas_previas: Optional[str] = None
    vacinado: bool = False

    # validador customizado (@field_validator do Pydantic v2)
    @field_validator('peso_kg')
    @classmethod
    def validar_peso(cls, valor: float) -> float:
        if valor <= 0:
            raise ValueError("O peso do animal deve ser obrigatoriamente maior que zero.")
        return valor

# schema de saída para devolver os dados para o usuário após salvar no banco
class AnimalResponse(AnimalCreate):
    id: UUID
    model_config = {"from_attributes": True}

#  classe para atualização de animais (Todos os campos são opcionais, permitindo atualizar apenas o necessário)
class AnimalUpdate(BaseModel):
    nome: Optional[str] = None
    especie: Optional[str] = None
    peso_kg: Optional[float] = None
    doencas_previas: Optional[str] = None
    vacinado: Optional[bool] = None

    @field_validator('peso_kg')
    @classmethod
    def validar_peso(cls, valor: Optional[float]) -> Optional[float]:
        if valor is not None and valor <= 0:
            raise ValueError("O peso do animal deve ser obrigatoriamente maior que zero.")
        return valor