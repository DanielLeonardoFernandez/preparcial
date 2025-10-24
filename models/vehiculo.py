# app/models/vehiculo.py
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship
from .association import VehiculoRutaLink

class Vehiculo(SQLModel, table=True):
    """
    Vehiculo (lo pedido en el enunciado).
    Campos mínimos para identificar buses y relacionarlos con rutas.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    placa: str = Field(index=True)
    marca: Optional[str] = None
    modelo: Optional[str] = None
    capacidad: Optional[int] = None
    origen: str = Field(default="Bogotá")  # regla del enunciado

    # relación many-to-many con Ruta
    rutas: List["Ruta"] = Relationship(back_populates="vehiculos", link_model=VehiculoRutaLink)
