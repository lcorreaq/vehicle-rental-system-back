from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories import vehiculo_repository


def crear_vehiculo(db: Session, vehiculo_data):

    return vehiculo_repository.create_vehiculo(
        db,
        vehiculo_data
    )


def obtener_todos_vehiculos(db: Session):

    return vehiculo_repository.get_all_vehiculos(db)


def obtener_vehiculo_por_id(
    db: Session,
    vehiculo_id: int
):

    vehiculo = vehiculo_repository.get_vehiculo_by_id(
        db,
        vehiculo_id
    )

    if not vehiculo:

        raise HTTPException(
            status_code=404,
            detail="Vehiculo no encontrado"
        )

    return vehiculo


def obtener_vehiculos_por_marca(
    db: Session,
    marca: str
):

    return vehiculo_repository.get_vehiculos_by_marca(
        db,
        marca
    )


def obtener_vehiculos_por_modelo(
    db: Session,
    modelo: str
):

    return vehiculo_repository.get_vehiculos_by_modelo(
        db,
        modelo
    )


def obtener_vehiculos_por_disponibilidad(
    db: Session,
    disponible: bool
):

    return vehiculo_repository.get_vehiculos_by_disponible(
        db,
        disponible
    )


def actualizar_vehiculo(
    db: Session,
    vehiculo_id: int,
    data
):

    vehiculo = vehiculo_repository.get_vehiculo_by_id(
        db,
        vehiculo_id
    )

    if not vehiculo:

        raise HTTPException(
            status_code=404,
            detail="Vehiculo no encontrado"
        )

    return vehiculo_repository.update_vehiculo(
        db,
        vehiculo,
        data
    )


def eliminar_vehiculo(
    db: Session,
    vehiculo_id: int
):

    vehiculo = vehiculo_repository.get_vehiculo_by_id(
        db,
        vehiculo_id
    )

    if not vehiculo:

        raise HTTPException(
            status_code=404,
            detail="Vehiculo no encontrado"
        )

    vehiculo_repository.delete_vehiculo(
        db,
        vehiculo
    )

    return {
        "message": "Vehiculo eliminado correctamente"
    }