import uuid #import que é um identificador único universal, usado para gerar IDs únicos para os registros do banco de dados para não usar a forma clássica e se tornar algo mais seguro
from sqlalchemy import Column, String, Float, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import Base

class Tutor(Base):
    __tablename__ = "tutores"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome = Column(String, nullable=False)
    cpf = Column(String(11), unique=True, nullable=False)
    telefone = Column(String, nullable=False)

    # Relacionamento: O SQLAlchemy entende que um tutor pode ter uma lista de animais
    animais = relationship("Animal", back_populates="tutor")

class Animal(Base):
    __tablename__ = "animais"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tutor_id = Column(UUID(as_uuid=True), ForeignKey("tutores.id"), nullable=False)
    nome = Column(String, nullable=False)
    especie = Column(String, nullable=False)
    peso_kg = Column(Float, nullable=False)
    doencas_previas = Column(Text, nullable=True)
    vacinado = Column(Boolean, nullable=False, default=False)
    tutor = relationship("Tutor", back_populates="animais")
    atendimentos = relationship("Atendimento", back_populates="animal")

class Atendimento(Base):
    __tablename__ = "atendimentos"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    animal_id = Column(UUID(as_uuid=True), ForeignKey("animais.id"), nullable=False)
    data_entrada = Column(DateTime, default=datetime.utcnow, nullable=False)
    status = Column(String, nullable=False, default="TRIAGEM") # triagem, aguardando vaga ou alta
    observacoes_legais = Column(Text, nullable=True)

    animal = relationship("Animal", back_populates="atendimentos")
    prescricoes = relationship("Prescricao", back_populates="atendimento")

class Prescricao(Base):
    __tablename__ = "prescricoes"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    atendimento_id = Column(UUID(as_uuid=True), ForeignKey("atendimentos.id"), nullable=False)
    tipo = Column(String, nullable=False) # tipo seria a parte de vacina, medicação e restrição alimentar
    descricao = Column(String, nullable=False)
    horario_aplicacao = Column(DateTime, nullable=False)
    concluida = Column(Boolean, default=False, nullable=False)

    atendimento = relationship("Atendimento", back_populates="prescricoes")