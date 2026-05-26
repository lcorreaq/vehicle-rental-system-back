from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.schemas.vehiculo_schema import (
    VehiculoCreate,
    VehiculoResponse
)

from app.services import vehiculo_service


router = APIRouter(
    prefix="/vehiculos",
    tags=["Vehiculos"]
)


@router.post(
    "/",
    response_model=VehiculoResponse
)
def crear_vehiculo(
    vehiculo: VehiculoCreate,
    db: Session = Depends(get_db)
):

    return vehiculo_service.crear_vehiculo(
        db,
        vehiculo
    )


@router.get(
    "/",
    response_model=list[VehiculoResponse]
)
def obtener_vehiculos(
    db: Session = Depends(get_db)
):

    return vehiculo_service.obtener_todos_vehiculos(
        db
    )


@router.get(
    "/{vehiculo_id}",
    response_model=VehiculoResponse
)
def obtener_vehiculo_por_id(
    vehiculo_id: int,
    db: Session = Depends(get_db)
):

    return vehiculo_service.obtener_vehiculo_por_id(
        db,
        vehiculo_id
    )


@router.get(
    "/marca/{marca}",
    response_model=list[VehiculoResponse]
)
def obtener_por_marca(
    marca: str,
    db: Session = Depends(get_db)
):

    return vehiculo_service.obtener_vehiculos_por_marca(
        db,
        marca
    )


@router.get(
    "/modelo/{modelo}",
    response_model=list[VehiculoResponse]
)
def obtener_por_modelo(
    modelo: str,
    db: Session = Depends(get_db)
):

    return vehiculo_service.obtener_vehiculos_por_modelo(
        db,
        modelo
    )


@router.get(
    "/disponible/{disponible}",
    response_model=list[VehiculoResponse]
)


def obtener_por_disponibilidad(
    disponible: bool,
    db: Session = Depends(get_db)
):

    return vehiculo_service.obtener_vehiculos_por_disponibilidad(
        db,
        disponible
    )


@router.put(
    "/{vehiculo_id}",
    response_model=VehiculoResponse
)
def actualizar_vehiculo(
    vehiculo_id: int,
    vehiculo_data: VehiculoCreate,
    db: Session = Depends(get_db)
):

    return vehiculo_service.actualizar_vehiculo(
        db,
        vehiculo_id,
        vehiculo_data
    )


@router.delete(
    "/{vehiculo_id}"
)
def eliminar_vehiculo(
    vehiculo_id: int,
    db: Session = Depends(get_db)
):

    return vehiculo_service.eliminar_vehiculo(
        db,
        vehiculo_id
    )