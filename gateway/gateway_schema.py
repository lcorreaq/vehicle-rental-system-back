from pydantic import BaseModel


class VehiculoCreate(BaseModel):

    marca: str
    modelo: str
    placa: str
    disponible: bool

class AlquilerCreate(BaseModel):
    vehiculo_id: int