from sqlalchemy.orm import Session

from app.models.vehiculo_model import Vehiculo


def create_vehiculo(db: Session, vehiculo_data):

    nuevo_vehiculo = Vehiculo(

        marca=vehiculo_data.marca,
        modelo=vehiculo_data.modelo,
        placa=vehiculo_data.placa,
        disponible=vehiculo_data.disponible

    )

    db.add(nuevo_vehiculo)

    db.commit()

    db.refresh(nuevo_vehiculo)

    return nuevo_vehiculo


def get_all_vehiculos(db: Session):

    return db.query(Vehiculo).all()


def get_vehiculo_by_id(db: Session, vehiculo_id: int):

    return db.query(Vehiculo).filter(
        Vehiculo.id == vehiculo_id
    ).first()



def get_vehiculos_by_marca(db: Session, marca: str):

    return db.query(Vehiculo).filter(
        Vehiculo.marca == marca
    ).all()


def get_vehiculos_by_modelo(db: Session, modelo: str):

    return db.query(Vehiculo).filter(
        Vehiculo.modelo == modelo
    ).all()


def get_vehiculos_by_disponible(db: Session, disponible: bool):

    return db.query(Vehiculo).filter(
        Vehiculo.disponible == disponible
    ).all()


def update_vehiculo(db: Session, vehiculo, data):

    vehiculo.marca = data.marca
    vehiculo.modelo = data.modelo
    vehiculo.placa = data.placa
    vehiculo.disponible = data.disponible

    db.commit()

    db.refresh(vehiculo)

    return vehiculo


def delete_vehiculo(db: Session, vehiculo):

    db.delete(vehiculo)

    db.commit()