from pydantic import BaseModel


class AlquilerCreate(BaseModel):
    vehiculo_id: int