from fastapi import Response
from fastapi.testclient import TestClient
from api import app
import pytest
import api
from MovieLibrary import MovieLibrary
from movies import Movie
import requests


@pytest.fixture
def test_library(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    library = MovieLibrary()

    monkeypatch.setattr(api, "library", library)

    return library

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "application": "CineMatch"
    }

def test_get_movies(test_library):
    movie = Movie("Interstellar", 2014, "sci-fi")
    test_library.add_movie(movie)
    response = client.get("/movies")
    assert response.status_code == 200
    assert len(test_library.movies) == 1 
    assert response.json()[0]["title"] == "Interstellar"

def test_add_movies(test_library):
    movie_data = {
        "title": "Interstellar",
        "year": 2014,
        "genres": ["Science Fiction", "Adventure"]
    }
    response = client.post("/movies", json=movie_data)
    assert response.status_code == 201
    assert response.json()["title"] == "Interstellar"
    assert len(test_library.movies) == 1

def test_add_duplicate_movie(test_library):
    movie_data = {
    "title": "Interstellar",
    "year": 2014,
    "genres": ["Science Fiction", "Adventure"]
}
    response = client.post("/movies", json=movie_data)
    assert response.status_code == 201
    response = client.post("/movies", json=movie_data)
    assert response.status_code == 409
    assert response.json()["detail"] == "Movie already exists"
    assert len(test_library.movies) == 1

def test_rate_movie(test_library):
    movie = Movie("Interstellar", 2014, "Science Fiction")
    test_library.add_movie(movie)
    rating_data = {
    "rating": 4.5
}
    response = client.patch("/movies/Interstellar/2014/rating",json=rating_data)
    assert response.status_code == 200
    assert response.json()["rating"] == 4.5
    assert movie.rating == 4.5

def test_invalid_rating(test_library):
    movie = Movie("Interstellar", 2014, "Science Fiction")
    test_library.add_movie(movie)
    rating_data = {"rating": 10}
    response = client.patch("/movies/Interstellar/2014/rating",json=rating_data)
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid rating"
    assert movie.rating is None

def test_rate_movie_not_found(test_library):
    rating_data = {"rating": 4.5}
    response = client.patch("/movies/Interstellar/2014/rating",json=rating_data)
    assert response.status_code == 404
    assert response.json()["detail"] == "Movie not found"
    assert len(test_library.movies) == 0

def test_delete_movie(test_library):
    movie = Movie("Interstellar", 2014, "Science Fiction")
    test_library.add_movie(movie) 
    response = client.delete("/movies/Interstellar/2014")
    assert response.status_code == 200
    assert response.json()["message"] == "Movie deleted successfully"
    assert len(test_library.movies) == 0

def test_delete_movie_not_found(test_library):
    response = client.delete("/movies/Interstellar/2014")
    assert response.status_code == 404
    assert response.json()["detail"] == "Movie not found"
    assert len(test_library.movies) == 0

def test_recommend_movies(test_library):
    movie1 = Movie("Inception", 2010, "Action")
    movie1.rate_movie(4.0)
    movie2 = Movie("The Dark Knight", 2008, "Action")
    movie2.rate_movie(5.0)
    movie3= Movie("Interstellar", 2014, "Science Fiction")
    movie3.rate_movie(4.5)

    test_library.add_movie(movie1)
    test_library.add_movie(movie2)
    test_library.add_movie(movie3)

    response = client.get("/recommendations?genre=Action")
    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["title"] == "The Dark Knight"
    assert response.json()[1]["title"] == "Inception"

def test_search_movies(monkeypatch):
    def fake_search_movies(title):
        return {
            "results": [
                {
                    "id": 157336,
                    "title": "Interstellar",
                    "release_date": "2014-11-05",
                    "genre_ids": [878, 12]                   
                }
            ]
        }
    monkeypatch.setattr(api, "search_movies", fake_search_movies)
    response = client.get("/movies/search?title=Interstellar")
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Interstellar"
    assert response.json()[0]["year"] == "2014"
    assert response.json()[0]["genres"] == ["Science Fiction", "Adventure"]

def test_search_movies_timeout(monkeypatch):
    def fake_search_movies(title):
        raise requests.exceptions.Timeout()
    monkeypatch.setattr(api, "search_movies", fake_search_movies)
    response = client.get("/movies/search?title=Interstellar")
    assert response.status_code == 504
    assert response.json()["detail"] == "TMDB request timed out"

def test_search_movies_connection_error(monkeypatch):
    def fake_search_movies(title):
        raise requests.exceptions.ConnectionError()
    monkeypatch.setattr(api, "search_movies", fake_search_movies)
    response = client.get("/movies/search?title=Interstellar")
    assert response.status_code == 502
    assert response.json()["detail"] == "Failed to retrieve movies from TMDB"


    