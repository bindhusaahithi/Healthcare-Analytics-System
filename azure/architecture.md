# Azure Deployment Architecture

## Target Architecture

- **Flask Web App** hosted on Azure App Service
- **Azure SQL Database** for production patient encounter storage
- **Azure Data Factory** for scheduled ingestion and transformation
- **Azure Blob Storage** as a raw landing zone for inbound files
- **Power BI** connected to curated SQL tables or exported CSV datasets

## Recommended Flow

1. Raw admission files land in Azure Blob Storage.
2. Azure Data Factory copies files into a staging area and applies data quality rules.
3. Curated records are loaded into Azure SQL tables such as `patient_encounters`.
4. The Flask application reads analytics-ready data from Azure SQL.
5. Power BI dashboards consume the same curated layer for executive reporting.

## Portfolio Talking Point

This project is structured so the same Flask code runs locally with SQLite for demo purposes and in Azure with Azure SQL by changing only the `DATABASE_URL` environment variable.
