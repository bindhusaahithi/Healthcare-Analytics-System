from __future__ import annotations

import json

import pandas as pd
import plotly

from ..models import PatientEncounter
from .analytics_core import build_dashboard_context, prepare_dataframe


def _load_dataframe() -> pd.DataFrame:
    rows = [row.to_dict() for row in PatientEncounter.query.all()]
    if not rows:
        return prepare_dataframe(pd.DataFrame())
    return prepare_dataframe(pd.DataFrame(rows))


def _to_json(fig) -> str:
    return json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)


def build_dashboard_payload() -> dict:
    context = build_dashboard_context(_load_dataframe())
    return {
        "kpis": context["kpis"],
        "filters": context["filters"],
        "charts": {
            chart_name: _to_json(figure)
            for chart_name, figure in context["charts"].items()
        },
        "table_rows": context["table_rows"],
    }
