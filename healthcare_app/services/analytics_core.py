from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

PLOT_BACKGROUND = "rgba(0,0,0,0)"
PAPER_BACKGROUND = "rgba(0,0,0,0)"
FONT_COLOR = "#18354f"
GRID_COLOR = "rgba(24, 53, 79, 0.10)"
SERIES_COLORS = ["#cf5c36", "#2d7f87", "#f1b24a", "#6c8a4f", "#8f5f80"]


def prepare_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df.copy()

    prepared = df.copy()
    prepared["admission_date"] = pd.to_datetime(prepared["admission_date"])
    prepared["discharge_date"] = pd.to_datetime(prepared["discharge_date"])
    prepared["length_of_stay"] = pd.to_numeric(prepared["length_of_stay"])
    prepared["treatment_cost"] = pd.to_numeric(prepared["treatment_cost"])
    prepared["satisfaction_score"] = pd.to_numeric(prepared["satisfaction_score"])
    prepared["comorbidity_score"] = pd.to_numeric(prepared["comorbidity_score"])

    if prepared["readmitted_30_days"].dtype == object:
        prepared["readmitted_30_days"] = (
            prepared["readmitted_30_days"].astype(str).str.lower() == "true"
        )
    else:
        prepared["readmitted_30_days"] = prepared["readmitted_30_days"].astype(bool)

    prepared["month"] = prepared["admission_date"].dt.to_period("M").astype(str)
    return prepared


def load_dataframe_from_csv(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        return pd.DataFrame()
    return prepare_dataframe(pd.read_csv(csv_path))


def apply_filters(
    df: pd.DataFrame,
    *,
    regions: list[str] | None = None,
    diagnoses: list[str] | None = None,
    risk_bands: list[str] | None = None,
    admission_range: tuple[pd.Timestamp, pd.Timestamp] | None = None,
) -> pd.DataFrame:
    if df.empty:
        return df.copy()

    filtered = df.copy()
    if regions:
        filtered = filtered[filtered["hospital_region"].isin(regions)]
    if diagnoses:
        filtered = filtered[filtered["diagnosis"].isin(diagnoses)]
    if risk_bands:
        filtered = filtered[filtered["risk_band"].isin(risk_bands)]
    if admission_range:
        start, end = admission_range
        filtered = filtered[
            filtered["admission_date"].between(pd.to_datetime(start), pd.to_datetime(end))
        ]

    return filtered


def _style_figure(fig: go.Figure) -> go.Figure:
    fig.update_layout(
        paper_bgcolor=PAPER_BACKGROUND,
        plot_bgcolor=PLOT_BACKGROUND,
        font={"family": "IBM Plex Sans, sans-serif", "color": FONT_COLOR},
        title={"font": {"family": "Space Grotesk, sans-serif", "size": 22}},
        margin={"l": 24, "r": 24, "t": 56, "b": 24},
        legend={"orientation": "h", "yanchor": "bottom", "y": 1.02, "x": 0},
        height=360,
    )
    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor=GRID_COLOR, zeroline=False)
    return fig


def build_dashboard_context(df: pd.DataFrame) -> dict[str, Any]:
    if df.empty:
        empty_figure = _style_figure(go.Figure())
        return {
            "kpis": {
                "total_encounters": 0,
                "readmission_rate": 0.0,
                "avg_length_of_stay": 0.0,
                "avg_treatment_cost": 0.0,
                "avg_satisfaction_score": 0.0,
                "high_risk_share": 0.0,
            },
            "filters": {
                "regions": [],
                "diagnoses": [],
                "risk_bands": [],
                "min_admission_date": None,
                "max_admission_date": None,
            },
            "charts": {
                "readmission_trend": empty_figure,
                "treatment_trend": empty_figure,
                "diagnosis_mix": empty_figure,
                "risk_distribution": empty_figure,
                "region_vs_cost": empty_figure,
            },
            "table_rows": [],
        }

    kpis = {
        "total_encounters": int(len(df)),
        "readmission_rate": float(round(df["readmitted_30_days"].mean() * 100, 2)),
        "avg_length_of_stay": float(round(df["length_of_stay"].mean(), 1)),
        "avg_treatment_cost": float(round(df["treatment_cost"].mean(), 2)),
        "avg_satisfaction_score": float(round(df["satisfaction_score"].mean(), 2)),
        "high_risk_share": float(round((df["risk_band"] == "High").mean() * 100, 2)),
    }

    readmission_by_month = (
        df.groupby("month")["readmitted_30_days"].mean().mul(100).reset_index()
    )
    treatment_trends = (
        df.groupby(["month", "treatment"]).size().reset_index(name="encounters")
    )
    diagnosis_mix = (
        df.groupby("diagnosis").size().reset_index(name="encounters").sort_values(
            "encounters", ascending=False
        )
    ).head(6)
    region_summary = (
        df.groupby("hospital_region")
        .agg(
            encounters=("encounter_id", "count"),
            readmission_rate=("readmitted_30_days", lambda s: round(s.mean() * 100, 2)),
            avg_cost=("treatment_cost", "mean"),
            avg_satisfaction=("satisfaction_score", "mean"),
        )
        .reset_index()
    )
    risk_summary = (
        df.groupby("risk_band").agg(encounters=("encounter_id", "count")).reset_index()
    )

    charts = {
        "readmission_trend": _style_figure(
            px.line(
                readmission_by_month,
                x="month",
                y="readmitted_30_days",
                markers=True,
                title="Monthly Readmission Rate",
                labels={"readmitted_30_days": "Readmission Rate (%)", "month": "Month"},
                color_discrete_sequence=[SERIES_COLORS[0]],
            )
        ).update_traces(line={"width": 4}, marker={"size": 9}),
        "treatment_trend": _style_figure(
            px.area(
                treatment_trends,
                x="month",
                y="encounters",
                color="treatment",
                title="Treatment Volume Trend",
                color_discrete_sequence=SERIES_COLORS,
            )
        ),
        "diagnosis_mix": _style_figure(
            px.bar(
                diagnosis_mix,
                x="diagnosis",
                y="encounters",
                title="Top Diagnoses",
                color="encounters",
                color_continuous_scale=[
                    [0.0, "#d8ebe6"],
                    [0.5, "#77aa9c"],
                    [1.0, "#2d7f87"],
                ],
            )
        ),
        "risk_distribution": _style_figure(
            px.pie(
                risk_summary,
                names="risk_band",
                values="encounters",
                title="Risk Band Distribution",
                hole=0.45,
                color_discrete_sequence=["#f1b24a", "#6c8a4f", "#cf5c36"],
            )
        ),
        "region_vs_cost": _style_figure(
            px.scatter(
                region_summary,
                x="readmission_rate",
                y="avg_cost",
                size="encounters",
                color="hospital_region",
                title="Regional Cost vs Readmission",
                labels={
                    "readmission_rate": "Readmission Rate (%)",
                    "avg_cost": "Average Cost",
                    "hospital_region": "Region",
                },
                color_discrete_sequence=SERIES_COLORS,
            )
        ),
    }

    return {
        "kpis": kpis,
        "filters": {
            "regions": sorted(df["hospital_region"].dropna().unique().tolist()),
            "diagnoses": sorted(df["diagnosis"].dropna().unique().tolist()),
            "risk_bands": sorted(df["risk_band"].dropna().unique().tolist()),
            "min_admission_date": df["admission_date"].min().date().isoformat(),
            "max_admission_date": df["admission_date"].max().date().isoformat(),
        },
        "charts": charts,
        "table_rows": region_summary.sort_values(
            "readmission_rate", ascending=False
        ).to_dict(orient="records"),
    }
