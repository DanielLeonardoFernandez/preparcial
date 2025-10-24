# app/models/destino.py
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class Destino(SQLModel, table=True):
    """
    Modelo Destino (lo pedido en el enunciado).
    Campos mínimos útiles para el catálogo.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    distancia_km: Optional[float] = None
    tiempo_estimado_min: Optional[int] = None
    descripcion: Optional[str] = None

    # relación hacia rutas (1:N)
    rutas: List["Ruta"] = Relationship(back_populates="destino")
