from __future__ import annotations

from datetime import date

from .extensions import db


class PatientEncounter(db.Model):
    __tablename__ = "patient_encounters"

    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.String(20), nullable=False, index=True)
    encounter_id = db.Column(db.String(20), nullable=False, unique=True, index=True)
    admission_date = db.Column(db.Date, nullable=False)
    discharge_date = db.Column(db.Date, nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(20), nullable=False)
    diagnosis = db.Column(db.String(120), nullable=False, index=True)
    treatment = db.Column(db.String(120), nullable=False)
    hospital_region = db.Column(db.String(50), nullable=False)
    length_of_stay = db.Column(db.Integer, nullable=False)
    treatment_cost = db.Column(db.Float, nullable=False)
    satisfaction_score = db.Column(db.Float, nullable=False)
    readmitted_30_days = db.Column(db.Boolean, nullable=False)
    risk_band = db.Column(db.String(20), nullable=False)
    comorbidity_score = db.Column(db.Integer, nullable=False)

    def to_dict(self) -> dict[str, str | int | float | bool | date]:
        return {
            "patient_id": self.patient_id,
            "encounter_id": self.encounter_id,
            "admission_date": self.admission_date.isoformat(),
            "discharge_date": self.discharge_date.isoformat(),
            "age": self.age,
            "gender": self.gender,
            "diagnosis": self.diagnosis,
            "treatment": self.treatment,
            "hospital_region": self.hospital_region,
            "length_of_stay": self.length_of_stay,
            "treatment_cost": self.treatment_cost,
            "satisfaction_score": self.satisfaction_score,
            "readmitted_30_days": self.readmitted_30_days,
            "risk_band": self.risk_band,
            "comorbidity_score": self.comorbidity_score,
        }
