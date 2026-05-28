from __future__ import annotations

import csv
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    source = root / "data" / "processed" / "patient_admissions_curated.csv"
    destination = root / "power_bi" / "patient_analytics_dataset.csv"
    destination.parent.mkdir(parents=True, exist_ok=True)

    with source.open(newline="", encoding="utf-8") as source_handle:
        rows = list(csv.DictReader(source_handle))

    with destination.open("w", newline="", encoding="utf-8") as destination_handle:
        writer = csv.DictWriter(destination_handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Exported Power BI dataset to {destination}")


if __name__ == "__main__":
    main()
