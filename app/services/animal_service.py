from uuid import UUID
from sqlalchemy.orm import Session
from app.models.entities import Animal
from app.schemas.domain import AnimalCreate
from app.schemas.domain import AnimalUpdate

def criar_animal(db: Session, animal_data: AnimalCreate):
    # Pydantic entrega os dados limpos e validados (animal_data) transformama esses dados no modelo do SQLAlchemy (Animal).
    # model_dump() converte o schema em um dicionário que o SQLAlchemy entende.
    novo_animal = Animal(**animal_data.model_dump())
    
    db.add(novo_animal) # Prepara para salvar
    db.commit()         # Salva de fato no banco (Commit)
    db.refresh(novo_animal) # Atualiza a variável com o ID e os dados finais gerados pelo banco
    
    return novo_animal

def listar_animais(db: Session):
    # faz um SELECT * FROM animais
    return db.query(Animal).all()

def atualizar_animal(db: Session, animal_id: UUID, animal_data: AnimalUpdate):
    # 1. Busca o animal no banco
    db_animal = db.query(Animal).filter(Animal.id == animal_id).first()
    if not db_animal:
        return None # Retorna vazio se não existir
    
    # 2. Transforma o schema num dicionário, ignorando os campos que o usuário não preencheu
    update_data = animal_data.model_dump(exclude_unset=True)
    
    # 3. Atualiza os valores do banco com os valores novos
    for key, value in update_data.items():
        setattr(db_animal, key, value)
        
    db.commit()
    db.refresh(db_animal)
    return db_animal

def deletar_animal(db: Session, animal_id: UUID):
    db_animal = db.query(Animal).filter(Animal.id == animal_id).first()
    if not db_animal:
        return False
        
    db.delete(db_animal)
    db.commit()
    return True