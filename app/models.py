# app/models.py
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

# Destino: un destino que los buses cubren (todos regresan a Bogotá por requerimiento)
class Destino(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    distancia_km: float
    tiempo_estimado_min: Optional[int] = None
    descripcion: Optional[str] = None

    # relacion: un destino puede tener varios vehiculos asignados
    vehiculos: List["Vehiculo"] = Relationship(back_populates="destino")


# Vehículo (asociado a un destino)
class Vehiculo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    placa: str = Field(index=True, nullable=False)
    marca: Optional[str] = None
    modelo: Optional[str] = None
    capacidad: Optional[int] = None
    origen: str = Field(default="Bogotá", nullable=False)  # requisito: todos regresan a Bogotá
    destino_id: Optional[int] = Field(default=None, foreign_key="destino.id")

    destino: Optional[Destino] = Relationship(back_populates="vehiculos")


# Pydantic /schemas para creación y respuesta
from pydantic import BaseModel

class DestinoCreate(BaseModel):
    nombre: str
    distancia_km: float
    tiempo_estimado_min: Optional[int] = None
    descripcion: Optional[str] = None

class DestinoRead(DestinoCreate):
    id: int

class VehiculoCreate(BaseModel):
    placa: str
    marca: Optional[str] = None
    modelo: Optional[str] = None
    capacidad: Optional[int] = None
    destino_id: Optional[int] = None

class VehiculoRead(VehiculoCreate):
    id: int
    origen: str
