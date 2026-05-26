from sqlalchemy import Column, Integer, String, Boolean

from app.database.connection import Base

class Vehiculo(Base):

    __tablename__ = "vehiculos"

    id = Column(Integer, primary_key=True, index=True)

    marca = Column(String(50), nullable=False)

    modelo = Column(String(50), nullable=False)

    placa = Column(String(6), unique=True, nullable=False)

    disponible = Column(Boolean, default=True)