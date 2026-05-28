from __future__ import annotations

from scripts.run_etl import curate_rows


def test_curate_rows_recalculates_length_of_stay() -> None:
    curated = curate_rows(
        [
            {
                "patient_id": "PT-1001",
                "encounter_id": "ENC-30001",
                "admission_date": "2024-01-01",
                "discharge_date": "2024-01-05",
                "age": "44",
                "gender": "Female",
                "diagnosis": "COPD",
                "treatment": "Respiratory Therapy",
                "hospital_region": "West",
                "length_of_stay": "1",
                "treatment_cost": "5040",
                "satisfaction_score": "4.0",
                "readmitted_30_days": "True",
                "risk_band": "Low",
                "comorbidity_score": "1",
            }
        ]
    )

    assert curated[0]["length_of_stay"] == "4"
    assert curated[0]["treatment_cost"] == "5040.00"
    assert curated[0]["satisfaction_score"] == "4.0"


def test_curate_rows_drops_invalid_stays() -> None:
    curated = curate_rows(
        [
            {
                "patient_id": "PT-1001",
                "encounter_id": "ENC-30001",
                "admission_date": "2024-01-05",
                "discharge_date": "2024-01-05",
                "age": "44",
                "gender": "Female",
                "diagnosis": "COPD",
                "treatment": "Respiratory Therapy",
                "hospital_region": "West",
                "length_of_stay": "1",
                "treatment_cost": "5040",
                "satisfaction_score": "4.0",
                "readmitted_30_days": "True",
                "risk_band": "Low",
                "comorbidity_score": "1",
            }
        ]
    )

    assert curated == []
