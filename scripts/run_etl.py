from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path


def curate_rows(raw_rows: list[dict[str, str]]) -> list[dict[str, str]]:
    curated = []
    for row in raw_rows:
        admission = datetime.strptime(row["admission_date"], "%Y-%m-%d")
        discharge = datetime.strptime(row["discharge_date"], "%Y-%m-%d")
        length_of_stay = (discharge - admission).days
        if length_of_stay <= 0:
            continue

        row["length_of_stay"] = str(length_of_stay)
        row["treatment_cost"] = f"{float(row['treatment_cost']):.2f}"
        row["satisfaction_score"] = f"{float(row['satisfaction_score']):.1f}"
        curated.append(row)
    return curated


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    raw_path = root / "data" / "raw" / "patient_admissions.csv"
    processed_path = root / "data" / "processed" / "patient_admissions_curated.csv"
    processed_path.parent.mkdir(parents=True, exist_ok=True)

    with raw_path.open(newline="", encoding="utf-8") as handle:
        raw_rows = list(csv.DictReader(handle))

    curated_rows = curate_rows(raw_rows)
    if not curated_rows:
        raise ValueError("No curated rows were produced from the raw dataset.")

    with processed_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(curated_rows[0].keys()))
        writer.writeheader()
        writer.writerows(curated_rows)

    print(f"Curated {len(curated_rows)} rows into {processed_path}")


if __name__ == "__main__":
    main()
