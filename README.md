# Virtue Backend

A robust FastAPI backend project with SQLAlchemy and Alembic integration.

## Project Structure
```text
.
├── app/                  # Application core
│   ├── api/              # API endpoints
│   │   └── v1/           # API version 1
│   ├── core/             # Configuration and settings
│   ├── db/               # Database connection and base models
│   ├── models/           # SQLAlchemy models
│   ├── schemas/          # Pydantic schemas
│   ├── services/         # Business logic and utilities
│   └── utils/            # Helper functions and constants
├── tests/                # Unit and integration tests
├── alembic/              # Database migration scripts
├── main.py               # Main entry point (local runner)
├── requirements.txt      # Project dependencies
└── .env.example          # Template for environment variables
```

## Setup Instructions

1.  **Clone the repository**
2.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    ```
3.  **Activate the virtual environment:**
    -   **Mac/Linux:** `source .venv/bin/activate`
    -   **Windows:** `.venv\Scripts\activate`
4.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
5.  **Configure environment variables:**
    -   Copy `.env.example` to `.env`
    -   Update the variables with your local settings (Database URL, Secret Key, etc.)
6.  **Initialize Database (Alembic):**
    ```bash
    alembic init alembic
    ```
    *Note: The project is already configured to read the database URL from settings in `alembic.ini` and `env.py` (once initialized).*
7.  **Run the application:**
    ```bash
    python main.py
    ```
    The API will be available at `http://localhost:8000`.

## Testing
Run tests using pytest:
```bash
pytest
```

## API Documentation
Once the server is running, visit:
-   **Swagger UI:** `http://localhost:8000/docs`
-   **ReDoc:** `http://localhost:8000/redoc`
