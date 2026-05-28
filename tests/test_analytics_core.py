from __future__ import annotations

from pathlib import Path

import pandas as pd

from healthcare_app.services.analytics_core import (
    apply_filters,
    build_dashboard_context,
    load_dataframe_from_csv,
)


def test_load_dataframe_from_csv_parses_types() -> None:
    df = load_dataframe_from_csv(
        Path("data/processed/patient_admissions_curated.csv")
    )

    assert not df.empty
    assert str(df["admission_date"].dtype).startswith("datetime64")
    assert df["readmitted_30_days"].dtype == bool


def test_apply_filters_limits_rows() -> None:
    df = load_dataframe_from_csv(
        Path("data/processed/patient_admissions_curated.csv")
    )
    filtered = apply_filters(
        df,
        regions=["West"],
        risk_bands=["High"],
    )

    assert not filtered.empty
    assert set(filtered["hospital_region"].unique()) == {"West"}
    assert set(filtered["risk_band"].unique()) == {"High"}


def test_build_dashboard_context_returns_expected_sections() -> None:
    df = pd.DataFrame(
        [
            {
                "patient_id": "PT-1",
                "encounter_id": "ENC-1",
                "admission_date": "2024-01-01",
                "discharge_date": "2024-01-04",
                "age": 60,
                "gender": "Female",
                "diagnosis": "COPD",
                "treatment": "Respiratory Therapy",
                "hospital_region": "West",
                "length_of_stay": 3,
                "treatment_cost": 8000.0,
                "satisfaction_score": 4.2,
                "readmitted_30_days": True,
                "risk_band": "High",
                "comorbidity_score": 3,
            }
        ]
    )

    context = build_dashboard_context(df.assign(admission_date=pd.to_datetime(df["admission_date"]), discharge_date=pd.to_datetime(df["discharge_date"]), month="2024-01"))

    assert context["kpis"]["total_encounters"] == 1
    assert "region_vs_cost" in context["charts"]
    assert len(context["table_rows"]) == 1
