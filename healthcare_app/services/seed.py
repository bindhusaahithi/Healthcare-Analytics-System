from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path

from ..extensions import db
from ..models import PatientEncounter


def load_processed_csv(csv_path: Path) -> int:
    if not csv_path.exists():
        return 0

    with csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)

    if not rows:
        return 0

    PatientEncounter.query.delete()
    for row in rows:
        db.session.add(
            PatientEncounter(
                patient_id=row["patient_id"],
                encounter_id=row["encounter_id"],
                admission_date=datetime.strptime(row["admission_date"], "%Y-%m-%d").date(),
                discharge_date=datetime.strptime(row["discharge_date"], "%Y-%m-%d").date(),
                age=int(row["age"]),
                gender=row["gender"],
                diagnosis=row["diagnosis"],
                treatment=row["treatment"],
                hospital_region=row["hospital_region"],
                length_of_stay=int(row["length_of_stay"]),
                treatment_cost=float(row["treatment_cost"]),
                satisfaction_score=float(row["satisfaction_score"]),
                readmitted_30_days=row["readmitted_30_days"].lower() == "true",
                risk_band=row["risk_band"],
                comorbidity_score=int(row["comorbidity_score"]),
            )
        )

    db.session.commit()
    return len(rows)
