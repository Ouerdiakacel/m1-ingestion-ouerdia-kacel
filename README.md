# m1-ingestion-ouerdia-kacel

Ingestion de l'API Vélib' Métropole vers la table `staging.velib_raw` (Oracle).

## Prérequis
- Base Oracle avec les migrations du dépôt `m1-db-ouerdia-kacel` jusqu'à la 001 (`001_staging_velib_raw.sql`).
- Python 3.11, puis : `python -m pip install -r requirements.txt`
- Copier `.env.example` en `.env` et renseigner les trois variables (le `.env` n'est jamais commité).

## Lancer
`python -m ingest.velib`
