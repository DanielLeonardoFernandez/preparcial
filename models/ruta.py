# app/models/ruta.py
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from .association import VehiculoRutaLink

class Ruta(SQLModel, table=True):
    """
    Ruta (simplificada): solo los primeros 4 campos exigidos:
      - id
      - nombre
      - origen (por defecto "Bogotá")
      - destino_id (FK a Destino)
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    origen: str = Field(default="Bogotá")
    destino_id: Optional[int] = Field(default=None, foreign_key="destino.id")

    # relación many-to-many con Vehiculo (mínima, mediante link_model)
    vehiculos: List["Vehiculo"] = Relationship(back_populates="rutas", link_model=VehiculoRutaLink)
    # relación inversa a Destino (definida en destino.py)
    destino: Optional["Destino"] = Relationship(back_populates="rutas")
