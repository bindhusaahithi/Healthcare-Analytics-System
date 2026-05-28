# Power BI Layer

Use `patient_analytics_dataset.csv` as the Power BI import file.

Recommended dashboard pages:

- Executive overview: total encounters, readmission rate, average cost, average length of stay
- Diagnosis analysis: diagnosis mix, readmission by diagnosis, region filters
- Treatment trends: monthly volume by treatment type
- Operations view: regional comparison of cost, satisfaction, and readmission metrics

Suggested DAX measures:

- `Readmission Rate = DIVIDE(SUM(patient_analytics_dataset[readmitted_30_days]), COUNT(patient_analytics_dataset[encounter_id]))`
- `Average Cost = AVERAGE(patient_analytics_dataset[treatment_cost])`
- `Average Length of Stay = AVERAGE(patient_analytics_dataset[length_of_stay])`
