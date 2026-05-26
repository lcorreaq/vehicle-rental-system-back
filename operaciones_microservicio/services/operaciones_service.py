from fastapi import HTTPException


from clients.vehiculos_client import (obtener_vehiculo, actualizar_disponibilidad)





def registrar_alquiler(data):
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!11")
    print(data)
    vehiculo_id = data.vehiculo_id

    vehiculo = obtener_vehiculo(
        vehiculo_id
    )

    if vehiculo["disponible"] == False:

        raise HTTPException(
            status_code=400,
            detail="El carro no está disponible"
        )
    

    actualizar_disponibilidad(
        vehiculo_id,
        False, vehiculo
    )

    

    return {
        "message": "Alquiler registrado correctamente"
    }



def cancelar_alquiler(vehiculo_id: int):

    vehiculo = obtener_vehiculo(vehiculo_id)

    if vehiculo["disponible"] == True:

        raise HTTPException(
            status_code=400,
            detail="El vehiculo ya esta disponible"
        )


    actualizar_disponibilidad(
        vehiculo_id,
        True,
        vehiculo
    )

    return {
        "message": "Alquiler cancelado correctamente"
    }

   