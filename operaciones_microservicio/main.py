from fastapi import FastAPI
from routes.operaciones_routes import router
from consul_register import register_service

async def lifespan(app: FastAPI):

    print("Iniciando operaciones service...")

    register_service()  

    yield

    print("Servidor detenido")


app = FastAPI(lifespan=lifespan)

app.include_router(router)