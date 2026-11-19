import requests
import os

GENRE_MAP = {
    28: "Action",
    12: "Adventure",
    16: "Animation",
    35: "Comedy",
    80: "Crime",
    99: "Documentary",
    18: "Drama",
    10751: "Family",
    14: "Fantasy",
    36: "History",
    27: "Horror",
    10402: "Music",
    9648: "Mystery",
    10749: "Romance",
    878: "Science Fiction",
    10770: "TV Movie",
    53: "Thriller",
    10752: "War",
    37: "Western"
}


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

def get_genres(genre_ids):
    genres = []

    for genre_id in genre_ids:
        if genre_id in GENRE_MAP:
            genres.append(GENRE_MAP[genre_id])

    return genres