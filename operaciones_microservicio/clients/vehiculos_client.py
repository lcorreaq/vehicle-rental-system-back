import requests
from fastapi import HTTPException


VEHICULOS_URL = "http://vehiculos-service:8000"


def obtener_vehiculo(vehiculo_id):

    response = requests.get(
        f"{VEHICULOS_URL}/vehiculos/{vehiculo_id}"
    )

    if response.status_code == 404:

        raise HTTPException(
            status_code=404,
            detail="Vehiculo no encontrado"
        )

    return response.json()


def actualizar_disponibilidad(
    vehiculo_id,
    disponible, vehiculo
):

    response = requests.put(
        f"{VEHICULOS_URL}/vehiculos/{vehiculo_id}",
        json={
            "marca": vehiculo["marca"],
            "modelo": vehiculo["modelo"],
            "placa": vehiculo["placa"],
            "disponible": disponible
        })

    if response.status_code != 200:

        raise HTTPException(
            status_code=response.status_code,
            detail="Error actualizando disponibilidad del vehiculo"
        )
        
    

    return response.json()