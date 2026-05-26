from fastapi import FastAPI
from routes import alquileres

app = FastAPI()

app.include_router(alquileres.router)