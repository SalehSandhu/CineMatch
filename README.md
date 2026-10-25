# 🎬 CineMatch — Movie Recommendation Application

CineMatch is a Python-based movie discovery and recommendation application that allows users to search for movies using The Movie Database (TMDB) API, manage a personal movie collection, rate movies, and receive personalised recommendations based on genre and ratings.

The project demonstrates object-oriented programming, REST API integration, JSON data persistence, error handling, and automated testing with pytest.

## ✨ Features

- **Movie Search:** Search for movies using the TMDB API.
- **Personal Movie Library:** Add movies to a local collection.
- **Duplicate Prevention:** Prevent duplicate entries using movie titles and release years.
- **Movie Ratings:** Rate movies from 1 to 5 with input validation.
- **Genre-Based Recommendations:** Discover movies in your collection that match a preferred genre.
- **Rating-Based Ranking:** Sort recommendations by rating, with unrated movies appearing last.
- **Multiple Genre Support:** Convert TMDB genre IDs into readable genre names.
- **JSON Persistence:** Save and load movie collections between sessions.
- **Automated Testing:** Use pytest to verify core functionality and mock external API requests.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| TMDB API | Movie search and metadata |
| Requests | HTTP requests and API integration |
| JSON | Local data persistence |
| pytest | Automated unit testing |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
CineMatch/
├── main.py                 # Application entry point
├── movies.py               # Movie class and rating validation
├── MovieLibrary.py         # Library management and recommendations
├── tmdb_api.py             # TMDB API integration and genre mapping
├── requirements.txt        # Project dependencies
├── .gitignore              # Git exclusions
└── tests/
    ├── test_movies.py
    ├── test_movie_library.py
    └── test_tmdb_api.py
```

The application creates a local `movies.json` file to store the user's movie collection.

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or later
- A TMDB API Read Access Token
- Git (optional)

### 1. Clone the repository

```bash
git clone https://github.com/SalehSandhu/CineMatch.git
cd CineMatch
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure your TMDB API token

Create a TMDB account and obtain an API Read Access Token from [The Movie Database](https://www.themoviedb.org/settings/api).

Set the token as an environment variable.

**Windows PowerShell:**

```powershell
$env:TMDB_READ_ACCESS_TOKEN = "your_tmdb_read_access_token"
```

**macOS/Linux:**

```bash
export TMDB_READ_ACCESS_TOKEN="your_tmdb_read_access_token"
```

Never commit your actual API token to GitHub.

### 4. Run the application

```bash
python main.py
```

Enter a movie title when prompted, browse the matching TMDB results, and select a movie to add to your collection.

## 🧠 Recommendation System

CineMatch includes a genre-based recommendation algorithm that:

1. Searches the user's movie collection for a requested genre.
2. Supports movies with multiple genres.
3. Matches genre names without case sensitivity.
4. Sorts matching movies by rating in descending order.
5. Places unrated movies at the end.

For example, given the following collection:

| Movie | Genre | User Rating |
|---|---|---|
| Interstellar | Adventure, Drama, Science Fiction | 5 |
| Inception | Action, Science Fiction | 4 |
| Titanic | Drama, Romance | 3 |

A recommendation request for `science fiction` would return:

1. Interstellar — 5/5
2. Inception — 4/5

The recommendation algorithm currently operates on movies saved in the user's personal library.

## 🧪 Automated Testing

CineMatch uses pytest to test application functionality.

Tests cover:

- Movie object creation
- Valid and invalid ratings
- Adding movies to a library
- Duplicate detection
- JSON saving and loading
- TMDB API response handling using mocking
- Genre-based recommendations
- Recommendation sorting
- TMDB genre conversion

Run the complete test suite:

```bash
python -m pytest -v
```

External API calls are mocked during relevant tests to avoid unnecessary network requests and improve test reliability.

## 🔒 Security

TMDB authentication uses an environment variable rather than a hardcoded access token.

Local environment files, Python cache files, and the user's personal movie collection are excluded from version control through `.gitignore`.

## 🗺️ Future Improvements

CineMatch is under active development. Planned enhancements include:

- [ ] Build REST API endpoints using FastAPI
- [ ] Replace JSON persistence with PostgreSQL
- [ ] Add more advanced recommendation algorithms
- [ ] Implement movie filtering and advanced search
- [ ] Create a frontend interface
- [ ] Deploy the application online

## 👨‍💻 Author

**Saleh Sandhu**

GitHub: [SalehSandhu](https://github.com/SalehSandhu)

Portfolio: [Saleh's Portfolio](https://salehsandhu.github.io/SalehPortfolio/)

---

*Built as a practical Python development project to strengthen backend engineering, API integration, software design, and automated testing skills.*
