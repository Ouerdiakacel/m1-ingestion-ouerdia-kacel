import hashlib
import json
import os
import uuid

import oracledb
import requests
from dotenv import load_dotenv

load_dotenv()

SOURCE = "velib"
URL = ("https://velib-metropole-opendata.smovengo.cloud/opendata/"
       "Velib_Metropole/station_status.json")
ID_FIELD = "station_id"


def fetch() -> list[dict]:
    """Appelle l'API et renvoie la liste des stations. Ne connaît pas la base."""
    resp = requests.get(URL, timeout=10)
    resp.raise_for_status()
    return resp.json()["data"]["stations"]


def connect() -> oracledb.Connection:
    user = os.environ["DB_USER"]
    pwd = os.environ["DB_PWD"]
    dsn = os.environ["DB_DSN"]
    return oracledb.connect(f"{user}/{pwd}@{dsn}")


def store(items: list[dict], run_id: str) -> int:
    """Insère une ligne par objet. Ne connaît pas l'API."""
    conn = connect()
    try:
        cur = conn.cursor()
        for item in items:
            external_id = str(item[ID_FIELD])
            raw = json.dumps(item, sort_keys=True)
            payload_hash = hashlib.sha256(raw.encode("utf-8")).hexdigest()
            cur.execute(
                """INSERT INTO velib_raw
                   (source, endpoint, external_id, run_id, payload, payload_hash)
                   VALUES (:1, :2, :3, :4, :5, :6)""",
                [SOURCE, URL, external_id, run_id, raw, payload_hash],
            )
        conn.commit()  # un seul commit : tout ou rien
    finally:
        conn.close()
    return len(items)


if __name__ == "__main__":
    run_id = uuid.uuid4().hex[:12]
    n = store(fetch(), run_id)
    print(f"run {run_id} : {n} insérées")
