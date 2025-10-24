# routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from database import get_session
import crud
from models import Destino, Vehiculo, Ruta

router = APIRouter()

# === DESTINOS ===
@router.post("/destinos/")
def crear_destino(destino: Destino, session: Session = Depends(get_session)):
    return crud.create_destino(session, destino)

@router.get("/destinos/")
def listar_destinos(session: Session = Depends(get_session)):
    return crud.list_destinos(session)

# === VEHICULOS ===
@router.post("/vehiculos/")
def crear_vehiculo(vehiculo: Vehiculo, session: Session = Depends(get_session)):
    return crud.create_vehiculo(session, vehiculo)

@router.get("/vehiculos/")
def listar_vehiculos(session: Session = Depends(get_session)):
    return crud.list_vehiculos(session)

# === RUTAS ===
@router.post("/rutas/")
def crear_ruta(ruta: Ruta, session: Session = Depends(get_session)):
    return crud.create_ruta(session, ruta)

@router.get("/rutas/")
def listar_rutas(session: Session = Depends(get_session)):
    return crud.list_rutas(session)
