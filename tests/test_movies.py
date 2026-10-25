from movies import Movie
import movies
import pytest

def test_movie_creation():
    movie_test = Movie("batman",2012,"action")

    assert movie_test.title == "batman"
    assert movie_test.year == 2012
    assert movie_test.genre == "action"
    assert movie_test.rating is None

def test_movie_rating():
    movie_test = Movie("batman",2012,"action")
    movie_test.rate_movie(2)

    assert movie_test.rating == 2

def test_invalid_rating():
    movie_test = Movie("batman",2012,"action")
    with pytest.raises(ValueError):
        movie_test.rate_movie(7)