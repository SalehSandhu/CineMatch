import tmdb_api

GENRE_MAP = {
    28: "Action",
    12: "Adventure",
    16: "Animation",
    35: "Comedy",
    80: "Crime",
    18: "Drama",
    14: "Fantasy",
    27: "Horror",
    9648: "Mystery",
    10749: "Romance",
    878: "Science Fiction",
    53: "Thriller"
}

def test_search_movies(monkeypatch):

    class FakeResponse:
        def raise_for_status(self):
            pass

        def json(self):
            return {
                "results": [
                    {
                        "title": "Interstellar",
                        "release_date": "2014-11-07"
                    }
                ]
            }

    def fake_get(url, headers, params, timeout):
        return FakeResponse()

    monkeypatch.setattr(tmdb_api.requests, "get", fake_get)

    data = tmdb_api.search_movies("Interstellar")

    assert data["results"][0]["title"] == "Interstellar"
    assert data["results"][0]["release_date"] == "2014-11-07"
    assert len(data["results"]) == 1

def get_genres(genre_ids):
    genres = []

    for genre_id in genre_ids:
        if genre_id in GENRE_MAP:
            genres.append(GENRE_MAP[genre_id])
    return genres

def test_get_genres():
    genre_ids = [28, 878]

    genres = get_genres(genre_ids)

    assert "Action" in genres
    assert "Science Fiction" in genres
    assert len(genres) == 2
