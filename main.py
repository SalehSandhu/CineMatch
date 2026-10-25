from math import e
from movies import Movie
from MovieLibrary import MovieLibrary
from tmdb_api import search_movies, get_genres

library = MovieLibrary()
library.load_movies()

def display_search_results(movies):
    for index, movie in enumerate(movies, start=1):
        release_date = movie.get("release_date") or ""
        year = release_date[:4] if release_date else "Unknown"
        print(f"{index}. {movie['title']} ({year})")

def select_movie(movies):
    while True:
        try:
            choice = int(input("Enter the number of the movie you want to add: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 1 <= choice <= len(movies):
            return movies[choice - 1]
        else:
            print("Invalid choice. Please try again.")

def save_selected_movie(selected_movie, library):
    genre_ids = selected_movie.get("genre_ids", [])
    genres = get_genres(genre_ids)
    genre_string = ", ".join(genres) if genres else "Unknown"

    release_date = selected_movie.get("release_date") or ""
    year = int(release_date[:4]) if release_date else None

    movie = Movie(selected_movie["title"], year, genre_string)

    if library.add_movie(movie):
        library.save_movies()
        print(f"Movie '{movie.title}' added to library.")
    else:
        print(f"Movie '{movie.title}' already in library.")

def main():
    library = MovieLibrary()
    library.load_movies()

    input_title = input("Enter a movie title: ")

    data = search_movies(input_title)
    movies = data["results"]

    if movies:
        display_search_results(movies)
        selected_movie = select_movie(movies)
        save_selected_movie(selected_movie, library)
        library.display_movies()
    else:
        print("No movies found.")


if __name__ == "__main__":
    main()