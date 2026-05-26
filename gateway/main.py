from fastapi import FastAPI
import requests
from consul_register import register_service
from gateway_schema import VehiculoCreate, AlquilerCreate
from fastapi.middleware.cors import CORSMiddleware
from fastapi import HTTPException


async def lifespan(app: FastAPI):

    print("Iniciando Gateway...")

    register_service()

    yield

    print("Gateway detenido")


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


VEHICULOS_URL = "http://vehiculos-service:8000"
OPERACIONES_URL = "http://operaciones-service:8000"



@app.get("/")
def home():

    return {
        "message": "Gateway funcionando"
    }


# -------------------
# VEHICULOS ROUTES
# -------------------

# Crear vehículo
@app.post("/vehiculos")
def crear_vehiculo(vehiculo: VehiculoCreate):

    response = requests.post(
        f"{VEHICULOS_URL}/vehiculos/",
        json=vehiculo.model_dump()
    )

    return response.json()


# Obtener todos los vehículos
@app.get("/vehiculos")
def obtener_vehiculos():

    response = requests.get(
        f"{VEHICULOS_URL}/vehiculos/"
    )

    return response.json()


# Obtener por id
@app.get("/vehiculos/{vehiculo_id}")
def obtener_por_id(vehiculo_id: int):

    response = requests.get(
        f"{VEHICULOS_URL}/vehiculos/{vehiculo_id}"
    )
    if not response:
        raise HTTPException(
            status_code=404,
            detail="Vehículo no encontrado"
        )
    return response.json()

# Obtener por marca
@app.get("/vehiculos/marca/{marca}")
def obtener_por_marca(marca: str):

    response = requests.get(
        f"{VEHICULOS_URL}/vehiculos/marca/{marca}"
    )

    return response.json()


# Obtener por modelo
@app.get("/vehiculos/modelo/{modelo}")
def obtener_por_modelo(modelo: str):

    response = requests.get(
        f"{VEHICULOS_URL}/vehiculos/modelo/{modelo}"
    )

    return response.json()


# Obtener por disponibilidad
@app.get("/vehiculos/disponible/{disponible}")
def obtener_por_disponibilidad(disponible: bool):

    response = requests.get(
        f"{VEHICULOS_URL}/vehiculos/disponible/{disponible}"
    )

    return response.json()


# Actualizar vehículo
@app.put("/vehiculos/{vehiculo_id}")
def actualizar_vehiculo(
    vehiculo_id: int,
    vehiculo: VehiculoCreate
):

    response = requests.put(
        f"{VEHICULOS_URL}/vehiculos/{vehiculo_id}",
        json=vehiculo.model_dump()
    )

    return response.json()


# Eliminar vehículo
@app.delete("/vehiculos/{vehiculo_id}")
def eliminar_vehiculo(vehiculo_id: int):

    response = requests.delete(
        f"{VEHICULOS_URL}/vehiculos/{vehiculo_id}"
    )

    return response.json()


# -------------------
# OPERACIONES ROUTES
# -------------------

@app.post("/alquileres")
def crear_alquiler(vehiculo_id: AlquilerCreate):
    response = requests.post(
        f"{OPERACIONES_URL}/alquileres",
        json = vehiculo_id.model_dump()
    )
    return response.json()


@app.patch("/alquileres/{vehiculo_id}/cancelar")
def cancelar(vehiculo_id: int):
    return requests.patch(
        f"{OPERACIONES_URL}/alquileres/{vehiculo_id}/cancelar"
    ).json()