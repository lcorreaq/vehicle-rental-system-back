from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base


from app.config.settings import DATABASE_URL

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def test_connection():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            print("Conexión a MySQL exitosa")
    except Exception as e:
        print("Error conectando a MySQL:", e)

Base = declarative_base()