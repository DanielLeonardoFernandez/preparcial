# crud.py
from sqlmodel import Session, select
from models import Destino, Vehiculo, Ruta
from typing import List, Optional

# === DESTINO ===
def create_destino(session: Session, destino: Destino) -> Destino:
    session.add(destino)
    session.commit()
    session.refresh(destino)
    return destino

def get_destino(session: Session, destino_id: int) -> Optional[Destino]:
    return session.get(Destino, destino_id)

def list_destinos(session: Session, limit: int = 100) -> List[Destino]:
    return session.exec(select(Destino).limit(limit)).all()

def update_destino(session: Session, destino_id: int, values: dict) -> Optional[Destino]:
    destino = session.get(Destino, destino_id)
    if not destino:
        return None
    for k, v in values.items():
        setattr(destino, k, v)
    session.add(destino)
    session.commit()
    session.refresh(destino)
    return destino

def delete_destino(session: Session, destino_id: int) -> bool:
    destino = session.get(Destino, destino_id)
    if not destino:
        return False
    session.delete(destino)
    session.commit()
    return True


# === VEHICULO ===
def create_vehiculo(session: Session, vehiculo: Vehiculo) -> Vehiculo:
    session.add(vehiculo)
    session.commit()
    session.refresh(vehiculo)
    return vehiculo

def get_vehiculo(session: Session, vehiculo_id: int) -> Optional[Vehiculo]:
    return session.get(Vehiculo, vehiculo_id)

def list_vehiculos(session: Session, limit: int = 100) -> List[Vehiculo]:
    return session.exec(select(Vehiculo).limit(limit)).all()

def update_vehiculo(session: Session, vehiculo_id: int, values: dict) -> Optional[Vehiculo]:
    vehiculo = session.get(Vehiculo, vehiculo_id)
    if not vehiculo:
        return None
    for k, v in values.items():
        setattr(vehiculo, k, v)
    session.add(vehiculo)
    session.commit()
    session.refresh(vehiculo)
    return vehiculo

def delete_vehiculo(session: Session, vehiculo_id: int) -> bool:
    vehiculo = session.get(Vehiculo, vehiculo_id)
    if not vehiculo:
        return False
    session.delete(vehiculo)
    session.commit()
    return True


# === RUTA ===
def create_ruta(session: Session, ruta: Ruta) -> Ruta:
    session.add(ruta)
    session.commit()
    session.refresh(ruta)
    return ruta

def get_ruta(session: Session, ruta_id: int) -> Optional[Ruta]:
    return session.get(Ruta, ruta_id)

def list_rutas(session: Session, limit: int = 100) -> List[Ruta]:
    return session.exec(select(Ruta).limit(limit)).all()

def update_ruta(session: Session, ruta_id: int, values: dict) -> Optional[Ruta]:
    ruta = session.get(Ruta, ruta_id)
    if not ruta:
        return None
    for k, v in values.items():
        setattr(ruta, k, v)
    session.add(ruta)
    session.commit()
    session.refresh(ruta)
    return ruta

def delete_ruta(session: Session, ruta_id: int) -> bool:
    ruta = session.get(Ruta, ruta_id)
    if not ruta:
        return False
    session.delete(ruta)
    session.commit()
    return True
