class Movie:
    def __init__(self, title, year, genre):
        self.title = title
        self.year = year
        self.genre = genre
        self.rating = None

    def rate_movie(self, rating):
        if not isinstance(rating, (int, float)) or isinstance(rating, bool):
            raise ValueError("Rating must be a number between 1 and 5")

        if not 1 <= rating <= 5:
            raise ValueError("Rating must be between 1 and 5")

        self.rating = rating
