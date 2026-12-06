import requests

SOURCE = "velib"
URL = ("https://velib-metropole-opendata.smovengo.cloud/opendata/"
       "Velib_Metropole/station_status.json")
ID_FIELD = "station_id"


def fetch() -> list[dict]:
    """Appelle l'API et renvoie la liste des stations. Ne connaît pas la base."""
    resp = requests.get(URL, timeout=10)
    resp.raise_for_status()
    return resp.json()["data"]["stations"]


if __name__ == "__main__":
    print(f"{len(fetch())} stations récupérées")
