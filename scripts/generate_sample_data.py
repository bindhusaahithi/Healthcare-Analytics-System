from __future__ import annotations

import csv
import random
from datetime import date, timedelta
from pathlib import Path

DIAGNOSES = [
    "Congestive Heart Failure",
    "Pneumonia",
    "Type 2 Diabetes",
    "Chronic Kidney Disease",
    "COPD",
    "Hypertension",
]
TREATMENTS = [
    "Medication Management",
    "Cardiac Rehabilitation",
    "Respiratory Therapy",
    "Renal Monitoring",
    "Diabetes Coaching",
]
REGIONS = ["Northeast", "South", "Midwest", "West"]
GENDERS = ["Female", "Male"]


def derive_risk_band(age: int, comorbidity_score: int, length_of_stay: int) -> str:
    total = age * 0.08 + comorbidity_score * 8 + length_of_stay * 2
    if total >= 35:
        return "High"
    if total >= 22:
        return "Medium"
    return "Low"


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    output_path = root / "data" / "raw" / "patient_admissions.csv"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    random.seed(42)
    start_date = date(2024, 1, 1)

    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "patient_id",
                "encounter_id",
                "admission_date",
                "discharge_date",
                "age",
                "gender",
                "diagnosis",
                "treatment",
                "hospital_region",
                "length_of_stay",
                "treatment_cost",
                "satisfaction_score",
                "readmitted_30_days",
                "risk_band",
                "comorbidity_score",
            ],
        )
        writer.writeheader()

        for idx in range(1, 751):
            admission = start_date + timedelta(days=random.randint(0, 430))
            length_of_stay = random.randint(2, 11)
            discharge = admission + timedelta(days=length_of_stay)
            age = random.randint(28, 88)
            comorbidity_score = random.randint(0, 5)
            diagnosis = random.choice(DIAGNOSES)
            treatment = random.choice(TREATMENTS)
            risk_band = derive_risk_band(age, comorbidity_score, length_of_stay)
            readmitted = random.random() < (0.12 + comorbidity_score * 0.05 + (0.06 if risk_band == "High" else 0))
            treatment_cost = round(random.uniform(3200, 16800) + length_of_stay * 240, 2)
            satisfaction = round(random.uniform(2.8, 4.9), 1)

            writer.writerow(
                {
                    "patient_id": f"PT-{1000 + idx}",
                    "encounter_id": f"ENC-{30000 + idx}",
                    "admission_date": admission.isoformat(),
                    "discharge_date": discharge.isoformat(),
                    "age": age,
                    "gender": random.choice(GENDERS),
                    "diagnosis": diagnosis,
                    "treatment": treatment,
                    "hospital_region": random.choice(REGIONS),
                    "length_of_stay": length_of_stay,
                    "treatment_cost": treatment_cost,
                    "satisfaction_score": satisfaction,
                    "readmitted_30_days": readmitted,
                    "risk_band": risk_band,
                    "comorbidity_score": comorbidity_score,
                }
            )

    print(f"Created sample raw dataset at {output_path}")


if __name__ == "__main__":
    main()
