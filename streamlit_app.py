from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from config import Config
from healthcare_app.services.analytics_core import (
    apply_filters,
    build_dashboard_context,
    load_dataframe_from_csv,
)

st.set_page_config(
    page_title="Healthcare Analytics System",
    page_icon=":bar_chart:",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_data(show_spinner=False)
def load_demo_dataframe(csv_path: str) -> pd.DataFrame:
    return load_dataframe_from_csv(Path(csv_path))


def render_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Sora:wght@600;700;800&display=swap');

        html, body, [class*="css"]  {
            font-family: "Manrope", sans-serif;
        }

        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        #MainMenu,
        footer {
            visibility: hidden;
            height: 0;
        }

        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(circle at top left, rgba(241, 178, 74, 0.20), transparent 18%),
                radial-gradient(circle at top right, rgba(45, 127, 135, 0.14), transparent 24%),
                linear-gradient(180deg, #f8f4ed 0%, #eef3f6 40%, #edf2f4 100%);
        }

        [data-testid="stSidebar"] {
            background:
                radial-gradient(circle at top left, rgba(255,255,255,0.45), transparent 22%),
                linear-gradient(180deg, #dbe5ee 0%, #d5e0ea 100%);
            border-right: 1px solid rgba(24, 53, 79, 0.08);
        }

        [data-testid="stSidebar"] .block-container {
            padding-top: 1.35rem;
        }

        .block-container {
            padding-top: 1.6rem;
            padding-bottom: 2.5rem;
            max-width: 1680px;
        }

        h1, h2, h3 {
            font-family: "Sora", sans-serif;
            letter-spacing: -0.03em;
        }

        .hero-shell {
            background:
                radial-gradient(circle at top right, rgba(241, 178, 74, 0.18), transparent 24%),
                linear-gradient(135deg, rgba(18, 48, 74, 0.98), rgba(45, 127, 135, 0.94));
            border-radius: 28px;
            padding: 28px 30px;
            color: #ffffff;
            box-shadow: 0 20px 48px rgba(18, 48, 74, 0.18);
            margin-bottom: 1.5rem;
        }

        .hero-grid {
            display: grid;
            grid-template-columns: minmax(0, 1.4fr) minmax(260px, 0.8fr);
            gap: 20px;
            align-items: end;
        }

        .hero-eyebrow {
            font-size: 0.8rem;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            opacity: 0.78;
            margin-bottom: 0.55rem;
        }

        .hero-title {
            font-size: 4.4rem;
            line-height: 1.02;
            font-weight: 800;
            margin: 0;
            max-width: 10ch;
        }

        .hero-copy {
            max-width: 72ch;
            margin-top: 1rem;
            color: rgba(255, 255, 255, 0.84);
            font-size: 1.08rem;
            line-height: 1.8;
        }

        .hero-badges {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 1rem;
        }

        .hero-badge {
            padding: 0.45rem 0.8rem;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.16);
            font-size: 0.85rem;
            font-weight: 600;
        }

        .hero-sidecard {
            background: rgba(255, 255, 255, 0.10);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 22px;
            padding: 20px 20px 16px;
            backdrop-filter: blur(10px);
        }

        .hero-sidecard-title {
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            opacity: 0.76;
            margin-bottom: 0.8rem;
        }

        .hero-stat {
            display: flex;
            justify-content: space-between;
            gap: 12px;
            padding: 0.7rem 0;
            border-top: 1px solid rgba(255, 255, 255, 0.10);
        }

        .hero-stat:first-of-type {
            border-top: 0;
            padding-top: 0;
        }

        .hero-stat-label {
            color: rgba(255, 255, 255, 0.72);
            font-size: 0.92rem;
        }

        .hero-stat-value {
            font-weight: 700;
        }

        .sidebar-card {
            background: rgba(255,255,255,0.52);
            border: 1px solid rgba(24, 53, 79, 0.08);
            border-radius: 24px;
            padding: 1rem 0.95rem 0.8rem;
            box-shadow: inset 0 1px 0 rgba(255,255,255,0.22);
            margin-bottom: 1rem;
        }

        .sidebar-title {
            font-family: "Sora", sans-serif;
            font-size: 1.02rem;
            color: #18354f;
            margin-bottom: 0.2rem;
        }

        .sidebar-copy {
            color: #597082;
            font-size: 0.88rem;
            line-height: 1.5;
            margin-bottom: 0.85rem;
        }

        .section-label {
            font-size: 0.82rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #cf5c36;
            font-weight: 700;
            margin-top: 0.2rem;
            margin-bottom: 0.4rem;
        }

        .subtle-copy {
            color: #5f7387;
            margin-bottom: 0.4rem;
        }

        .filter-summary {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin: 0.75rem 0 1.2rem;
        }

        .filter-pill {
            border-radius: 999px;
            background: rgba(255,255,255,0.72);
            border: 1px solid rgba(24, 53, 79, 0.08);
            padding: 0.5rem 0.85rem;
            color: #18354f;
            font-size: 0.86rem;
            font-weight: 600;
        }

        [data-testid="stMetric"] {
            background: rgba(255,255,255,0.82);
            border: 1px solid rgba(24, 53, 79, 0.08);
            border-radius: 22px;
            padding: 1.05rem 1rem 0.95rem 1rem;
            box-shadow: 0 16px 40px rgba(24, 53, 79, 0.08);
            min-height: 118px;
        }

        [data-testid="stMetricLabel"] {
            font-weight: 700;
        }

        [data-testid="stMetricValue"] {
            font-size: 2.2rem;
        }

        .insight-band {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 14px;
            margin: 0.3rem 0 1.3rem;
        }

        .insight-card {
            background: rgba(255,255,255,0.76);
            border: 1px solid rgba(24, 53, 79, 0.08);
            border-radius: 22px;
            padding: 1rem 1rem 0.95rem;
            box-shadow: 0 16px 40px rgba(24, 53, 79, 0.06);
        }

        .insight-kicker {
            font-size: 0.78rem;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #cf5c36;
            font-weight: 700;
            margin-bottom: 0.45rem;
        }

        .insight-title {
            color: #18354f;
            font-weight: 800;
            font-size: 1rem;
            margin-bottom: 0.3rem;
        }

        .insight-copy {
            color: #5f7387;
            font-size: 0.91rem;
            line-height: 1.55;
        }

        div[data-testid="stPlotlyChart"] {
            background: rgba(255,255,255,0.82);
            border: 1px solid rgba(24, 53, 79, 0.08);
            border-radius: 24px;
            padding: 0.7rem 0.7rem 0.25rem 0.7rem;
            box-shadow: 0 16px 40px rgba(24, 53, 79, 0.08);
        }

        [data-testid="stDataFrame"] {
            border-radius: 24px;
            overflow: hidden;
            border: 1px solid rgba(24, 53, 79, 0.08);
        }

        .table-shell,
        .info-shell {
            background: rgba(255,255,255,0.82);
            border: 1px solid rgba(24, 53, 79, 0.08);
            border-radius: 24px;
            padding: 1.15rem 1.15rem 0.5rem;
            box-shadow: 0 16px 40px rgba(24, 53, 79, 0.08);
        }

        .download-shell {
            margin-top: 0.75rem;
        }

        .stMultiSelect label, .stDateInput label {
            font-weight: 700;
            color: #18354f;
        }

        @media (max-width: 1100px) {
            .hero-grid,
            .insight-band {
                grid-template-columns: 1fr;
            }

            .hero-title {
                font-size: 3rem;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def format_filter_state(selected: list[str], total: int, label: str) -> str:
    if not selected or len(selected) == total:
        return f"{label}: All"
    if len(selected) == 1:
        return f"{label}: {selected[0]}"
    return f"{label}: {len(selected)} selected"


def main() -> None:
    df = load_demo_dataframe(str(Config.PROCESSED_DATA_PATH))
    render_styles()

    if df.empty:
        st.error(
            "No curated dataset found. Run `python scripts/generate_sample_data.py` and `python scripts/run_etl.py` first."
        )
        return

    with st.sidebar:
        st.markdown(
            """
            <div class="sidebar-card">
              <div class="sidebar-title">Demo Controls</div>
              <div class="sidebar-copy">
                Narrow the dataset by geography, diagnosis, risk band, and date to simulate executive dashboard review scenarios.
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        all_regions = sorted(df["hospital_region"].unique().tolist())
        all_diagnoses = sorted(df["diagnosis"].unique().tolist())
        all_risk_bands = sorted(df["risk_band"].unique().tolist())

        st.caption("Leave any filter empty to include all values.")
        regions = st.multiselect("Hospital region", all_regions)
        diagnoses = st.multiselect("Diagnosis", all_diagnoses)
        risk_bands = st.multiselect("Risk band", all_risk_bands)
        date_range = st.date_input(
            "Admission range",
            value=(
                df["admission_date"].min().date(),
                df["admission_date"].max().date(),
            ),
        )

        st.divider()
        st.markdown(
            """
            <div class="sidebar-card">
              <div class="sidebar-title">Deployment Fit</div>
              <div class="sidebar-copy">
                This Streamlit surface is ready for a recruiter-facing live demo on Streamlit Community Cloud.
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if isinstance(date_range, tuple) and len(date_range) == 2:
        admission_range = (pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1]))
    else:
        admission_range = None

    filtered_df = apply_filters(
        df,
        regions=regions,
        diagnoses=diagnoses,
        risk_bands=risk_bands,
        admission_range=admission_range,
    )
    context = build_dashboard_context(filtered_df)

    for figure_name, height in {
        "readmission_trend": 430,
        "risk_distribution": 430,
        "treatment_trend": 430,
        "diagnosis_mix": 430,
        "region_vs_cost": 460,
    }.items():
        context["charts"][figure_name].update_layout(height=height)

    st.markdown(
        """
        <div class="hero-shell">
          <div class="hero-grid">
            <div>
              <div class="hero-eyebrow">Healthcare Analytics System</div>
              <h1 class="hero-title">Healthcare Analytics Command Center</h1>
              <div class="hero-copy">
                Live demo for healthcare operations analytics with reusable KPI logic, Azure-ready data workflows,
                Power BI export support, and an executive-friendly monitoring experience.
              </div>
              <div class="hero-badges">
                <span class="hero-badge">Streamlit Live Demo</span>
                <span class="hero-badge">Flask + Plotly</span>
                <span class="hero-badge">Azure SQL Ready</span>
                <span class="hero-badge">Power BI Export</span>
                <span class="hero-badge">Tested ETL Pipeline</span>
              </div>
            </div>
            <div class="hero-sidecard">
              <div class="hero-sidecard-title">Project Signals</div>
              <div class="hero-stat">
                <span class="hero-stat-label">Analytics surfaces</span>
                <span class="hero-stat-value">Flask + Streamlit</span>
              </div>
              <div class="hero-stat">
                <span class="hero-stat-label">Data pipeline</span>
                <span class="hero-stat-value">Raw -> Curated -> BI</span>
              </div>
              <div class="hero-stat">
                <span class="hero-stat-label">Cloud story</span>
                <span class="hero-stat-value">Azure-ready</span>
              </div>
              <div class="hero-stat">
                <span class="hero-stat-label">Quality guardrails</span>
                <span class="hero-stat-value">Tests + CI</span>
              </div>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-label">Active Scope</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtle-copy">Current filters and date scope for the executive snapshot below.</div>',
        unsafe_allow_html=True,
    )
    min_date, max_date = date_range
    filter_pills = [
        format_filter_state(regions, len(all_regions), "Regions"),
        format_filter_state(diagnoses, len(all_diagnoses), "Diagnoses"),
        format_filter_state(risk_bands, len(all_risk_bands), "Risk bands"),
        f"Admissions: {min_date.isoformat()} to {max_date.isoformat()}",
    ]
    st.markdown(
        "<div class='filter-summary'>"
        + "".join(f"<span class='filter-pill'>{pill}</span>" for pill in filter_pills)
        + "</div>",
        unsafe_allow_html=True,
    )

    highest_region = (
        pd.DataFrame(context["table_rows"]).sort_values("readmission_rate", ascending=False).iloc[0]
        if context["table_rows"]
        else None
    )
    highest_diagnosis = (
        filtered_df["diagnosis"].value_counts().idxmax() if not filtered_df.empty else "N/A"
    )
    insight_cards = [
        (
            "Operational Risk",
            f"{context['kpis']['high_risk_share']}% of encounters are tagged high risk.",
            "A meaningful share of the population may need tighter care coordination and discharge planning."
        ),
        (
            "Regional Watch",
            f"{highest_region['hospital_region']} has the highest readmission rate." if highest_region is not None else "No regional data available.",
            f"Current filtered readmission rate is {highest_region['readmission_rate']}%." if highest_region is not None else "Adjust filters to restore the regional comparison."
        ),
        (
            "Diagnosis Mix",
            f"{highest_diagnosis} is the leading diagnosis in the current slice.",
            "This helps frame which patient cohorts are driving utilization and care demand."
        ),
    ]
    st.markdown(
        "<div class='insight-band'>"
        + "".join(
            f"<div class='insight-card'><div class='insight-kicker'>{kicker}</div><div class='insight-title'>{title}</div><div class='insight-copy'>{copy}</div></div>"
            for kicker, title, copy in insight_cards
        )
        + "</div>",
        unsafe_allow_html=True,
    )

    metric_columns = st.columns(6, gap="medium")
    metric_columns[0].metric("Encounters", f"{context['kpis']['total_encounters']:,}")
    metric_columns[1].metric("Readmission Rate", f"{context['kpis']['readmission_rate']}%")
    metric_columns[2].metric("Avg LOS", f"{context['kpis']['avg_length_of_stay']} days")
    metric_columns[3].metric("Avg Cost", f"${context['kpis']['avg_treatment_cost']:,.0f}")
    metric_columns[4].metric(
        "Avg Satisfaction", f"{context['kpis']['avg_satisfaction_score']}/5"
    )
    metric_columns[5].metric("High-Risk Share", f"{context['kpis']['high_risk_share']}%")

    st.markdown('<div class="section-label">Executive Snapshot</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtle-copy">A quick operational read on performance, utilization, and risk.</div>',
        unsafe_allow_html=True,
    )
    summary_left, summary_right = st.columns([1.45, 1], gap="medium")
    with summary_left:
        st.plotly_chart(
            context["charts"]["readmission_trend"],
            use_container_width=True,
            config={"displayModeBar": False},
        )
    with summary_right:
        st.plotly_chart(
            context["charts"]["risk_distribution"],
            use_container_width=True,
            config={"displayModeBar": False},
        )

    trend_left, trend_right = st.columns([1.45, 1], gap="medium")
    with trend_left:
        st.plotly_chart(
            context["charts"]["treatment_trend"],
            use_container_width=True,
            config={"displayModeBar": False},
        )
    with trend_right:
        st.plotly_chart(
            context["charts"]["diagnosis_mix"],
            use_container_width=True,
            config={"displayModeBar": False},
        )

    st.plotly_chart(
        context["charts"]["region_vs_cost"],
        use_container_width=True,
        config={"displayModeBar": False},
    )

    st.markdown('<div class="section-label">Regional Operations Table</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtle-copy">A recruiter-friendly drill-down view that mirrors the operational layer of the project.</div>',
        unsafe_allow_html=True,
    )
    table_df = pd.DataFrame(context["table_rows"])
    with st.container():
        st.markdown('<div class="table-shell">', unsafe_allow_html=True)
        st.dataframe(
            table_df.rename(
                columns={
                    "hospital_region": "Region",
                    "encounters": "Encounters",
                    "readmission_rate": "Readmission Rate (%)",
                    "avg_cost": "Average Cost",
                    "avg_satisfaction": "Average Satisfaction",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)

    info_left, info_right = st.columns([1.15, 0.85], gap="medium")
    with info_left:
        st.markdown('<div class="info-shell">', unsafe_allow_html=True)
        st.markdown("### Architecture Summary")
        st.markdown(
            """
            - `data/raw/` stores the ingested admissions layer.
            - `scripts/run_etl.py` standardizes and validates records into `data/processed/`.
            - Shared analytics services power both the Flask dashboard and this Streamlit demo.
            - `power_bi/patient_analytics_dataset.csv` supports downstream BI reporting.
            - Azure SQL configuration is environment-driven for cloud deployment storytelling.
            """
        )
        st.markdown('</div>', unsafe_allow_html=True)
    with info_right:
        st.markdown('<div class="info-shell download-shell">', unsafe_allow_html=True)
        st.markdown("### Export")
        st.write("Download the filtered analytics slice used in this live demo.")
        st.download_button(
            "Download filtered dataset as CSV",
            data=filtered_df.to_csv(index=False).encode("utf-8"),
            file_name="healthcare_filtered_dataset.csv",
            mime="text/csv",
            use_container_width=True,
        )
        st.markdown('</div>', unsafe_allow_html=True)


if __name__ == "__main__":
    main()
