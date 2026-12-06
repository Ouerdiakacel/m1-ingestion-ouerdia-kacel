# m1-ingestion-ouerdia-kacel

Ingestion de l'API Vélib' Métropole vers la table `staging.velib_raw` (Oracle).

## API choisie
- URL : https://velib-metropole-opendata.smovengo.cloud/opendata/Velib_Metropole/station_status.json
- La liste est sous data.stations
- Champ identifiant : station_id


## Prérequis
- Base Oracle avec les migrations du dépôt `m1-db-ouerdia-kacel` jusqu'à la 001 (`001_staging_velib_raw.sql`).
- Python 3.11, puis : `python -m pip install -r requirements.txt`
- Copier `.env.example` en `.env` et renseigner les trois variables (le `.env` n'est jamais commité).

## Lancer
`python -m ingest.velib`

## Trois lancements
run c79697866381 : 1525 insérées, 0 doublons
run 3a7221caa368 : 291 insérées, 1234 doublons
run 1a002b357ab7 : 0 insérées, 1525 doublons

Résultats obtenus sur la base de développement avec la première version du script (python ingest_velib.py, même logique que ingest/velib.py avant la séparation en deux dépôts).


