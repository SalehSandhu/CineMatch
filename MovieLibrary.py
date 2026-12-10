from movies import Movie
import json

import movies

class MovieLibrary:

    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        for x in self.movies:
            if x.title.lower() == movie.title.lower() and x.year == movie.year:
                return False
                
        self.movies.append(movie)
        return True
    
    def display_movies(self):
        for x in self.movies:
            print(x.title, x.year, x.genre, x.rating)

    def search_movie(self, title, year=None):
        for x in self.movies:
            if x.title.lower() == title.lower() and (year is None or x.year == year) :
                return x
    
        return None

    def save_movies(self):
        movie_data = []

        for movie in self.movies:
            movie_data.append({
                "title": movie.title,
                "year": movie.year,
                "genre": movie.genre,
                "rating": movie.rating
            })
        
        with open("movies.json", "w", encoding="utf-8") as file:
            json.dump(movie_data, file, indent=4)   

    def load_movies(self):

        try:
            with open("movies.json", "r", encoding="utf-8") as file:
                movie_data = json.load(file)
                temp_movies = []

            for item in movie_data:
                movie = Movie(item["title"],item["year"],item["genre"])
                if item["rating"] is not None:
                    movie.rate_movie(item["rating"])
                temp_movies.append(movie)
            
            self.movies = temp_movies

        except FileNotFoundError:
            print("No saved movies found.")                 

    def recommend_by_genre(self, genre):
        recommend_list = []

        for movie in self.movies:
            movie_genres = movie.genre.lower().split(", ")

            if genre.lower() in movie_genres:
                recommend_list.append(movie)

        recommend_list = sorted(
            recommend_list,
            key=lambda movie: movie.rating if movie.rating is not None else 0,
            reverse=True
        )

        return recommend_list

    def delete_movie(self, title, year):
            movie = self.search_movie(title, year)
            if movie:
                self.movies.remove(movie)
                return True
            return False
        