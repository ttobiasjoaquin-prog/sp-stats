import json
import requests

# 1. Obtener permiso temporal de Spotify
r_token = requests.get(
    "https://spotify.com"
).json()
token = r_token["accessToken"]


# 2. Función para pedir los números del álbum
def get_playcount(album_id):
  headers = {"Authorization": "Bearer " + token}
  params = {
      "operationName": "queryAlbumTracks",
      "variables": json.dumps(
          {"uri": "spotify:album:" + album_id, "offset": 0, "limit": 300}
      ),
      "extensions": json.dumps({
          "persistedQuery": {
              "version": 1,
              "sha256Hash": (
                  "3ea563e1d68f486d8df30f69de9dcedae74c77e684b889ba7408c589d30f7f2e"
              ),
          }
      }),
  }

  r_playcount = requests.get(
      "https://spotify.com",
      headers=headers,
      params=params,
  ).json()

  total = 0
  for track in r_playcount["data"]["album"]["tracks"]["items"]:
    nombre = track["track"]["name"]
    reproducciones = int(track["track"]["playcount"])
    total += reproducciones
    print(f"{nombre}: {reproducciones:,}")

  print(f"\nTOTAL DEL ÁLBUM: {total:,}")


# 3. AQUÍ PONES EL ID DE TU ÁLBUM (dentro de las comillas)
get_playcount("04Duapg2mN1Vykd895xcfZ")
