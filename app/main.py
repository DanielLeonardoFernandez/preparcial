# app/main.py
from fastapi import FastAPI, HTTPException, Depends
from typing import List
from sqlmodel import Session
from .database import create_db_and_tables, get_session
from .models import Destino, Vehiculo, DestinoCreate, DestinoRead, VehiculoCreate, VehiculoRead

import uvicorn

app = FastAPI(title="Sigmotoa - Catálogo de Rutas", version="1.0")

# Inicializar DB al arrancar
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# --- DESTINOS ---
@app.post("/destinos/", response_model=DestinoRead, tags=["Destinos"])
def create_destino(destino_in: DestinoCreate, session: Session = Depends(get_session)):
    destino = Destino.from_orm(destino_in)
    session.add(destino)
    session.commit()
    session.refresh(destino)
    return destino

@app.get("/destinos/", response_model=List[DestinoRead], tags=["Destinos"])
def list_destinos(limit: int = 100, session: Session = Depends(get_session)):
    destinos = session.exec("SELECT * FROM destino LIMIT :limit", {"limit": limit}) if False else session.exec(session.query(Destino).limit(limit))  # fallback, but we'll use SQLModel select
    from sqlmodel import select
    return session.exec(select(Destino).limit(limit)).all()

@app.get("/destinos/{destino_id}", response_model=DestinoRead, tags=["Destinos"])
def get_destino(destino_id: int, session: Session = Depends(get_session)):
    destino = session.get(Destino, destino_id)
    if not destino:
        raise HTTPException(status_code=404, detail="Destino no encontrado")
    return destino

@app.put("/destinos/{destino_id}", response_model=DestinoRead, tags=["Destinos"])
def update_destino(destino_id: int, destino_in: DestinoCreate, session: Session = Depends(get_session)):
    destino = session.get(Destino, destino_id)
    if not destino:
        raise HTTPException(status_code=404, detail="Destino no encontrado")
    destino.nombre = destino_in.nombre
    destino.distancia_km = destino_in.distancia_km
    destino.tiempo_estimado_min = destino_in.tiempo_estimado_min
    destino.descripcion = destino_in.descripcion
    session.add(destino)
    session.commit()
    session.refresh(destino)
    return destino

@app.delete("/destinos/{destino_id}", tags=["Destinos"])
def delete_destino(destino_id: int, session: Session = Depends(get_session)):
    destino = session.get(Destino, destino_id)
    if not destino:
        raise HTTPException(status_code=404, detail="Destino no encontrado")
    session.delete(destino)
    session.commit()
    return {"ok": True, "message": "Destino eliminado"}


# --- VEHICULOS ---
@app.post("/vehiculos/", response_model=VehiculoRead, tags=["Vehiculos"])
def create_vehiculo(veh_in: VehiculoCreate, session: Session = Depends(get_session)):
    veh = Vehiculo.from_orm(veh_in)
    session.add(veh)
    session.commit()
    session.refresh(veh)
    return veh

@app.get("/vehiculos/", response_model=List[VehiculoRead], tags=["Vehiculos"])
def list_vehiculos(limit: int = 100, session: Session = Depends(get_session)):
    from sqlmodel import select
    return session.exec(select(Vehiculo).limit(limit)).all()

@app.get("/vehiculos/{veh_id}", response_model=VehiculoRead, tags=["Vehiculos"])
def get_vehiculo(veh_id: int, session: Session = Depends(get_session)):
    veh = session.get(Vehiculo, veh_id)
    if not veh:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    return veh

@app.put("/vehiculos/{veh_id}", response_model=VehiculoRead, tags=["Vehiculos"])
def update_vehiculo(veh_id: int, veh_in: VehiculoCreate, session: Session = Depends(get_session)):
    veh = session.get(Vehiculo, veh_id)
    if not veh:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    veh.placa = veh_in.placa
    veh.marca = veh_in.marca
    veh.modelo = veh_in.modelo
    veh.capacidad = veh_in.capacidad
    veh.destino_id = veh_in.destino_id
    session.add(veh)
    session.commit()
    session.refresh(veh)
    return veh

@app.delete("/vehiculos/{veh_id}", tags=["Vehiculos"])
def delete_vehiculo(veh_id: int, session: Session = Depends(get_session)):
    veh = session.get(Vehiculo, veh_id)
    if not veh:
        raise HTTPException(status_code=404, detail="Vehículo no encontrado")
    session.delete(veh)
    session.commit()
    return {"ok": True, "message": "Vehículo eliminado"}


# Run (solo si ejecutas este archivo directamente)
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
