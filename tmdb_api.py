import requests
import os

def search_movies(title):
    url = "https://api.themoviedb.org/3/search/movie"

    token = os.getenv("TMDB_READ_ACCESS_TOKEN")

    headers = {
        "Authorization": f"Bearer {token}",
        "accept": "application/json"
    }

    params = {
        "query": title
    }

    response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=10
    )

    response.raise_for_status()

    return response.json()
