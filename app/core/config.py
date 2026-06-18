from pydantic_settings import BaseSettings

#a classe vai procurar no arquivo .env as variáveis com o mesmo nome das variáveis definidas na classe
class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    PORT: int = 8000

    #class Config é para cravar configurações da classe Settings, como o nome do arquivo .env
    class Config:
        env_file = ".env"

settings = Settings()