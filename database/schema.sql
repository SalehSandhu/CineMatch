CREATE TABLE movies(
    movie_id INTEGER GENERATED ALWAYS AS IDENTITY primary key,
    title VARCHAR(255) NOT NULL,
    release_year INTEGER NOT NULL,
    rating NUMERIC(2,1) CHECK (rating BETWEEN 1 AND 5)
)