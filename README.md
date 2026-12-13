# CineMatch – Movie Data and Recommendation Platform

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-green)
![Pytest](https://img.shields.io/badge/Testing-Pytest-orange)
![Status](https://img.shields.io/badge/Status-In_Development-yellow)

## Project Overview

CineMatch is a Python-based application designed to retrieve, process, store and analyse movie data through integration with The Movie Database (TMDB) API.

The application provides a REST API for managing movie collections, searching external datasets, recording user ratings and generating genre-based recommendations.

Developed as an independent portfolio project, CineMatch demonstrates practical skills in Python development, data integration, software testing, data management and analytical problem-solving.

The project is being progressively developed into a data platform incorporating relational databases, automated data pipelines and analytical dashboards.

## Key Features

- **External API Integration:** Retrieves real-world movie metadata from the TMDB API.
- **Data Transformation:** Processes raw API responses into structured, application-ready data.
- **Data Validation:** Validates movie records and user ratings while preventing duplicate entries.
- **Data Persistence:** Stores and retrieves movie records using JSON.
- **REST API:** Provides endpoints for creating, retrieving, updating and deleting movie records.
- **Recommendation System:** Generates genre-based recommendations ranked by user ratings.
- **Error Handling:** Handles external API failures, connection errors and request timeouts.
- **Automated Testing:** Validates application functionality using pytest, mocked API responses and isolated test environments.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and data processing |
| FastAPI | REST API development |
| Pydantic | Request validation |
| TMDB API | External data source |
| JSON | Local data persistence |
| Requests | External HTTP requests |
| Pytest | Automated testing |
| HTTPX | API testing |
| Git & GitHub | Version control |
| Swagger UI | Interactive API documentation |

## System Architecture

```text
TMDB API
    |
    v
Data Extraction
    |
    v
Data Transformation
    |
    v
Application Logic & Validation
    |
    +----> JSON Data Storage
    |
    v
FastAPI REST API
    |
    v
Client / Swagger UI
```

The application separates external data retrieval, business logic, persistence and API functionality to support maintainability and future development.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome message |
| GET | `/health` | Application health check |
| GET | `/movies` | Retrieve saved movies |
| GET | `/movies/search` | Search TMDB movie data |
| POST | `/movies` | Add a movie |
| PATCH | `/movies/{title}/{year}/rating` | Update a movie rating |
| DELETE | `/movies/{title}/{year}` | Delete a movie |
| GET | `/recommendations` | Retrieve genre-based recommendations |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SalehSandhu/CineMatch.git
cd CineMatch
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment using Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the TMDB API

Obtain a TMDB API Read Access Token and configure it as an environment variable.

```powershell
$env:TMDB_READ_ACCESS_TOKEN = "your_token_here"
```

API credentials should not be committed to version control.

### 5. Start the application

```bash
python -m uvicorn api:app --reload
```

Interactive API documentation is available at:

http://127.0.0.1:8000/docs

## Testing and Reliability

The project uses automated testing to improve application reliability and identify regressions during development.

The test suite covers:

- Movie creation and rating validation.
- Duplicate record prevention.
- Data persistence and retrieval.
- Movie searching and deletion.
- Recommendation filtering and ranking.
- REST API functionality and HTTP status codes.
- External API failures and timeouts.

External API requests are mocked during relevant automated tests to reduce dependencies on network availability and external services.

Run the test suite using:

```bash
python -m pytest -v
```

## Development Roadmap

### Phase 1 – Python Application Development

- [x] Object-oriented application design
- [x] External API integration
- [x] Data extraction and transformation
- [x] JSON data persistence
- [x] Data validation and duplicate prevention

### Phase 2 – REST API Development

- [x] FastAPI integration
- [x] CRUD endpoints
- [x] Request validation
- [x] Error handling
- [x] Automated API testing

### Phase 3 – Database Integration

- [ ] PostgreSQL integration
- [ ] Relational database design
- [ ] SQLAlchemy integration
- [ ] Database queries and transactions
- [ ] Migration from JSON to database storage

### Phase 4 – Data Engineering and Automation

- [ ] Develop ETL pipelines
- [ ] Automate external data collection
- [ ] Implement data cleaning and transformation workflows
- [ ] Introduce logging and monitoring
- [ ] Implement database-level data quality checks

### Phase 5 – Data Analytics and Visualisation

- [ ] Exploratory data analysis using pandas
- [ ] SQL-based analytical queries
- [ ] Identify trends across movie datasets
- [ ] Develop interactive Power BI dashboards
- [ ] Communicate insights through data visualisation

### Phase 6 – Deployment and Engineering Practices

- [ ] Docker containerisation
- [ ] CI/CD using GitHub Actions
- [ ] Application deployment
- [ ] Performance optimisation

## Technical Competencies

This project demonstrates practical experience in:

- Python programming and object-oriented design.
- Data extraction, transformation and storage.
- REST API development and integration.
- Analytical and systematic problem-solving.
- Data validation and quality assurance.
- Automated software testing and debugging.
- Modular application architecture.
- Version control and technical documentation.

## Current Project Status

CineMatch is under active development. The core Python application and REST API are functional, with automated tests covering key application behaviours.

The next development milestone is PostgreSQL integration, establishing the foundation for automated data pipelines and analytical reporting.

## Data Source

Movie metadata is provided by [The Movie Database (TMDB)](https://www.themoviedb.org/).

This product uses the TMDB API but is not endorsed or certified by TMDB.

## Author

**Saleh Sandhu**

Computer Science graduate with an interest in data engineering, data analytics, process automation and Python development.

- [GitHub](https://github.com/SalehSandhu)
- [Portfolio](https://salehsandhu.github.io/SalehPortfolio/)
