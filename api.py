from fastapi import FastAPI
from MovieLibrary import MovieLibrary
from tmdb_api import search_movies,get_genres
from pydantic import BaseModel
from movies import Movie
from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

library = MovieLibrary()
library.load_movies()

@app.get("/")
def home():
    return {"message": "Welcome to CineMatch"}

@app.get("/health")
def health():
    return {"status": "healthy",
    "application": "CineMatch"}

@app.get("/movies")
def get_movies():
    return library.movies

@app.get("/movies/search")
def search(title: str):
    results = []

    try:
        data = search_movies(title)
    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code = 504,
            detail="TMDB request timed out"
        )
    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Failed to retrieve movies from TMDB"
        )


    movies = data["results"]

    for movie in movies:
        release_date = movie.get("release_date") or ""
        year = release_date[:4] if release_date else "Unknown"
        updated_movie = {
        "id": movie["id"],
        "title": movie["title"],
        "year": year,
        "genres": get_genres(movie["genre_ids"])
    }

        results.append(updated_movie)
    return results

class MovieCreate(BaseModel):
    title: str
    year: int  
    genres: list[str]

class MovieRating(BaseModel):
    rating: float

@app.post("/movies", status_code=201)
def create_movie(movie: MovieCreate):

    title = movie.title
    year = movie.year
    genres = ", ".join(movie.genres)
    new_movie = Movie(title, year, genres)

    success = library.add_movie(new_movie)

    if not success:
        raise HTTPException(
            status_code=409,
            detail="Movie already exists"
        )

    try:
        library.save_movies()
    except OSError:
        raise HTTPException(
            status_code=500,
            detail="Failed to save movie"
        )

    return new_movie

@app.patch("/movies/{title}/{year}/rating")
def rate_movie(title: str, year: int, rating: MovieRating):
    movie = library.search_movie(title, year)
    if not movie:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )
        
    try:
        movie.rate_movie(rating.rating)
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid rating"
        )

    try:
        library.save_movies()
    except OSError:
        raise HTTPException(
            status_code=500,
            detail="Failed to save movie"
        )
    return movie
   
@app.delete("/movies/{title}/{year}")
def delete_movie(title: str, year: int):
    success = library.delete_movie(title, year)
    if not success:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )
    try:
        library.save_movies()
    except OSError:
        raise HTTPException(
            status_code=500,
            detail="Failed to save movie"
        )
    return {"message": "Movie deleted successfully"}

@app.get("/recommendations")
def recommend_movies(genre: str):
    recommendations = library.recommend_by_genre(genre)
    return recommendations

@app.get("/")
def home():
    return{"message": "Welcome to CineMatch"}


@app.get("/health")
def health():
    return{
        "status": "healthy",
        "application": "CineMatch"
    }
