from app.models.base import SessionLocal

#função pra abrir uma sessão no banco e que deixa ela será fechada ao final da requisição
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()