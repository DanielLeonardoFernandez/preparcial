# app/crud.py
from sqlmodel import Session, select
from .models import Destino, Vehiculo
from typing import List, Optional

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
    dest = session.get(Destino, destino_id)
    if not dest:
        return None
    for k, v in values.items():
        setattr(dest, k, v)
    session.add(dest)
    session.commit()
    session.refresh(dest)
    return dest

def delete_destino(session: Session, destino_id: int) -> bool:
    dest = session.get(Destino, destino_id)
    if not dest:
        return False
    session.delete(dest)
    session.commit()
    return True


# Vehiculos
def create_vehiculo(session: Session, veh: Vehiculo) -> Vehiculo:
    session.add(veh)
    session.commit()
    session.refresh(veh)
    return veh

def get_vehiculo(session: Session, veh_id: int) -> Optional[Vehiculo]:
    return session.get(Vehiculo, veh_id)

def list_vehiculos(session: Session, limit: int = 100) -> List[Vehiculo]:
    return session.exec(select(Vehiculo).limit(limit)).all()

def update_vehiculo(session: Session, veh_id: int, values: dict) -> Optional[Vehiculo]:
    veh = session.get(Vehiculo, veh_id)
    if not veh:
        return None
    for k, v in values.items():
        setattr(veh, k, v)
    session.add(veh)
    session.commit()
    session.refresh(veh)
    return veh

def delete_vehiculo(session: Session, veh_id: int) -> bool:
    veh = session.get(Vehiculo, veh_id)
    if not veh:
        return False
    session.delete(veh)
    session.commit()
    return True
