from sqlalchemy import create_engine # esse import é para criar a conexão com o banco de dados
from sqlalchemy.orm import declarative_base, sessionmaker #já esse aqui é para criar as classes que vão representar as tabelas do banco de dados e para criar as sessões de conexão com o banco de dados
from app.core.config import settings #importando as configurações do arquivo config.py

#o sqlalchemy precisa usar o driver 'psycopg2' para se conectar ao postgresql

SQLALCHEMY_DATABASE_URL = settings.DATABASE_URL.replace("postgresql://", "postgresql+psycopg2://")
engine = create_engine(SQLALCHEMY_DATABASE_URL) #fazendo a conexão com o banco de dados usando a URL que tá no arquivo .env
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) #criando a sessão de conexão com o banco de dados, onde autocommit é para não commitar as mudanças automaticamente e autoflush é para não enviar as mudanças para o banco de dados automaticamente
Base = declarative_base() #classe base para as classes que vão herdar as tabelas do banco de dados