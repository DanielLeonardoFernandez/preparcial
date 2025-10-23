# app/sample_data.py
from sqlmodel import Session, select
from .database import engine, create_db_and_tables
from .models import Destino, Vehiculo

def seed():
    create_db_and_tables()
    with Session(engine) as session:
        if session.exec(select(Destino)).first():
            return  # ya hay datos
        destino1 = Destino(nombre="Cali", distancia_km=460.5, tiempo_estimado_min=360, descripcion="Ruta directa")
        destino2 = Destino(nombre="Medellín", distancia_km=415.2, tiempo_estimado_min=300, descripcion="Ruta rápida")
        session.add(destino1)
        session.add(destino2)
        session.commit()
        veh1 = Vehiculo(placa="ABC123", marca="Mercedes", modelo="2020", capacidad=48, destino_id=destino1.id)
        veh2 = Vehiculo(placa="XYZ987", marca="Scania", modelo="2018", capacidad=52, destino_id=destino2.id)
        session.add(veh1)
        session.add(veh2)
        session.commit()
        print("Datos semilla añadidos.")
