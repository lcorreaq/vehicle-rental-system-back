from pydantic import BaseModel


class VehiculoBase(BaseModel):

    marca: str

    modelo: str

    placa: str

    disponible: bool = True


class VehiculoCreate(VehiculoBase):

    pass


class VehiculoResponse(VehiculoBase):

    id: int

    class Config:
        from_attributes = True