from turtle import title
from movies import Movie
from MovieLibrary import MovieLibrary
import movies

def test_add_movie():
    test_library = MovieLibrary()
    test_movie = Movie("batman", 2012, "action")
    test_library.add_movie(test_movie)

    assert len(test_library.movies) == 1
    assert test_library.movies[0].title == "batman"

def test_duplicate_movie():
    test_library = MovieLibrary()
    test_movie = Movie("interstellar", 2014, "scifi")
    test_movie_1 = Movie("interstellar", 2014, "scifi")

    test_library.add_movie(test_movie)
    test_library.add_movie(test_movie_1)

    assert len(test_library.movies) == 1

def test_save_and_load_movies(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    test_library = MovieLibrary()
    test_movie = Movie("Interstellar", 2014, "Sci-Fi")
    test_library.add_movie(test_movie)
    test_library.save_movies()

    test_library1 = MovieLibrary()
    test_library1.load_movies()

    assert len(test_library1.movies) == 1
    assert test_library1.movies[0].title == "Interstellar"

def test_recommend_by_genre():
    library = MovieLibrary()

    library.add_movie(Movie("Interstellar", 2014, "Sci-Fi"))
    library.add_movie(Movie("Inception", 2010, "Sci-Fi"))
    library.add_movie(Movie("Batman", 2022, "Action"))

    recommendations = library.recommend_by_genre("sci-fi")

    assert len(recommendations) == 2
    assert recommendations[0].title == "Interstellar"
    assert recommendations[1].title == "Inception"

    recommendations = library.recommend_by_genre("comedy")

    assert len(recommendations) == 0
    

def test_recommendations_sorted_by_rating():
    library = MovieLibrary()

    movie1 = Movie("Interstellar", 2014, "Sci-Fi")
    movie2 = Movie("Inception", 2010, "Sci-Fi")
    movie3 = Movie("The Matrix", 1999, "Sci-Fi")

    movie1.rate_movie(3)
    movie2.rate_movie(5)

    library.add_movie(movie1)
    library.add_movie(movie2)
    library.add_movie(movie3)

    recommendations = library.recommend_by_genre("sci-fi")

    assert recommendations[0].title == "Inception"
    assert recommendations[1].title == "Interstellar"
    assert recommendations[2].title == "The Matrix"

def test_recommend_multiple_genres():
    library = MovieLibrary()

    movie1 = Movie("Interstellar", 2014, "Adventure, Drama, Science Fiction")
    movie2 = Movie("Inception", 2010, "Action, Science Fiction")
    movie3 = Movie("Titanic", 1997, "Drama, Romance")

    library.add_movie(movie1)
    library.add_movie(movie2)
    library.add_movie(movie3)

    recommendations = library.recommend_by_genre("science fiction")

    assert any(movie.title == "Interstellar" for movie in recommendations)

def test_search_movie_by_year():
    movie = Movie("Interstellar", 2014, "Sci-Fi")
    movie_library = MovieLibrary()
    movie_library.add_movie(movie)
    result = movie_library.search_movie("Interstellar", 2014)
    assert result is movie

def test_search_movie_wrong_year():
    movie_library = MovieLibrary()
    movie = Movie("Interstellar", 2014, "Sci-Fi")
    movie_library.add_movie(movie)
    result = movie_library.search_movie("Interstellar", 2015)
    assert result is None

def test_search_movie_same_title():
    movie_library = MovieLibrary()
    movie1 = Movie("Interstellar", 2014, "Sci-Fi")
    movie2 = Movie("Interstellar", 2015, "Sci-Fi")
    movie_library.add_movie(movie1)
    movie_library.add_movie(movie2)
    result = movie_library.search_movie("Interstellar", 2014)
    assert result is movie1

def test_search_movie_same_title_without_year():
    movie_library = MovieLibrary()
    movie = Movie("Interstellar", 2014, "Sci-Fi")
    movie_library.add_movie(movie)
    result = movie_library.search_movie("Interstellar")
    assert result is movie

def test_delete_movie_success():
    movie_library = MovieLibrary()
    movie = Movie("Interstellar", 2014, "Sci-Fi")
    movie_library.add_movie(movie)
    success = movie_library.delete_movie("Interstellar", 2014)
    assert movie not in movie_library.movies

def test_delete_movie_not_found():
    movie_library = MovieLibrary()
    movie = Movie("Interstellar", 2014, "Sci-Fi")
    movie_library.add_movie(movie)
    movie_library.delete_movie("Inception", 2010)
    assert movie in movie_library.movies

def test_delete_movie_same_title():
    movie_library = MovieLibrary()
    movie1 = Movie("The Lion King", 1994, "Animation")
    movie2 = Movie("The Lion King", 2019, "Adventure")
    movie_library.add_movie(movie1)
    movie_library.add_movie(movie2)
    success = movie_library.delete_movie("The Lion King", 1994)
    assert success is True
    assert movie1 not in movie_library.movies
    assert movie2 in movie_library.movies

def test_delete_movie_same_title_without_year():
    movie_library = MovieLibrary()
    movie = Movie("Interstellar", 2014, "Sci-Fi")
    movie_library.add_movie(movie)