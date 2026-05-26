from fastapi import APIRouter
from services.operaciones_service import registrar_alquiler, cancelar_alquiler
from schemas.operaciones_schema import AlquilerCreate

from services.operaciones_service import registrar_alquiler, cancelar_alquiler



router = APIRouter()


@router.post("/alquileres")
def crear_alquiler(data: AlquilerCreate):

    return registrar_alquiler(data)


@router.patch("/alquileres/{vehiculo_id}/cancelar")
def cancelar(vehiculo_id: int):

    return cancelar_alquiler(vehiculo_id)



