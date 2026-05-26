from fastapi import FastAPI
from app.models import vehiculo_model
from app.controllers import vehiculo_controller
from app.database.connection import test_connection, Base, engine
import time
from sqlalchemy.exc import OperationalError
from app.consul_register import register_service


def init_db_with_retry(retries=10, delay=3):

    for i in range(retries):
        try:
            Base.metadata.create_all(bind=engine)
            print("✅ Base de datos lista")
            return

        except OperationalError as e:
            print(f"⏳ Intento {i+1} fallido, esperando DB...")
            time.sleep(delay)

    raise Exception("❌ No se pudo conectar a MySQL después de varios intentos")

async def lifespan(app: FastAPI):

    print("Iniciando servicio...")

    init_db_with_retry()

    register_service() 

    yield

    print("Servidor detenido")
    
app = FastAPI(lifespan=lifespan)



app.include_router(
    vehiculo_controller.router
)


@app.get("/")
def home():

    return {
        "message": "Vehiculos service funcionando"
    }

