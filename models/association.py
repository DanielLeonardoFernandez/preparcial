# app/models/association.py
from typing import Optional
from sqlmodel import SQLModel, Field

class VehiculoRutaLink(SQLModel, table=True):
    """
    Tabla mínima intermedia many-to-many entre Vehiculo y Ruta.
    Solo contiene las FK compuestas como PKs.
    """
    vehiculo_id: Optional[int] = Field(default=None, foreign_key="vehiculo.id", primary_key=True)
    ruta_id: Optional[int] = Field(default=None, foreign_key="ruta.id", primary_key=True)
