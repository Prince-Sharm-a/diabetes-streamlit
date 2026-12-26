from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func

from models import Base

class Patient(Base):
    __tablename__ = 'patients'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    pregnancies = Column(Integer, nullable=False)
    glucose = Column(Float, nullable=False)
    blood_pressure = Column(Float, nullable=False)
    skin_thickness = Column(Float, nullable=False)
    insulin = Column(Float, nullable=False)
    bmi = Column(Float, nullable=False)
    diabetes_pedigree_function = Column(Float, nullable=False)
    age = Column(Integer, nullable=False)
    prediction = Column(String(10), nullable=False)
    probability = Column(Float, nullable=False)
    created_at = Column(DateTime, default=func.now())
    doctor_id = Column(Integer, nullable=False)

    def __repr__(self):
        return f'<Patient {self.name} - Prediction: {self.prediction}>'