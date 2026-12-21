
# QueryWise

### AI-Powered Text-to-SQL Interface with Guardrails and Hallucination Detection

## About the Project

QueryWise is an AI-powered database intelligence platform that aims to let users retrieve information from authorised databases using natural-language questions instead of manually writing SQL queries.

The system will use Large Language Models (LLMs) to generate SQL queries and apply security guardrails before execution. It will also include hallucination detection and result verification to improve the reliability of generated queries.

## Project Objectives

- Natural-language database querying
- AI-powered SQL generation
- Automatic database schema inspection
- SQL validation and security guardrails
- Safe, read-only query execution
- Hallucination detection and result verification
- SQL explanations and query history
- Result visualisation and analytics

## Technology Stack

### Currently implemented

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Psycopg
- Alembic
- Pytest

### Planned technologies

- React
- Large Language Models (LLMs)
- LangChain / LangGraph
- JWT Authentication
- Docker

## Current Development Progress

The initial backend and database foundation have been implemented.

- FastAPI application with home and health-check endpoints.
- PostgreSQL database integration.
- SQLAlchemy ORM configuration.
- Initial User database model.
- Alembic database migrations.
- Separate application and migration database accounts.
- Database permissions and environment-based configuration.
- Automated API and database integration tests.

Current automated test result: 3 tests passed.

## Planned Development

1. User authentication and account management.
2. External database connection management.
3. Automatic database schema inspection.
4. LLM integration and Text-to-SQL generation.
5. SQL validation and security guardrails.
6. Query execution and hallucination verification.
7. Query history and result analytics.
8. React frontend development.
9. Evaluation, testing and deployment.

## Project Structure

```text
QueryWise/
├── backend/
│   ├── app/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── api/
│   │   └── services/
│   ├── migrations/
│   ├── tests/
│   └── requirements.txt
├── docs/
│   └── database-setup.md
├── frontend/
├── .env.example
├── .gitignore
├── alembic.ini
└── README.md
```

## Setup Instructions

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install backend dependencies:

```powershell
pip install -r backend/requirements.txt
```

4. Copy `.env.example` to `.env` and configure your database credentials.
5. Configure PostgreSQL roles and permissions using the database setup guide.
6. Apply database migrations:

```powershell
alembic upgrade head
```

7. Run the automated tests:

```powershell
python -m pytest backend/tests -v
```

8. Start the FastAPI development server:

```powershell
uvicorn backend.app.main:app --reload
```

API documentation will be available at:

http://127.0.0.1:8000/docs

For detailed PostgreSQL configuration, refer to `docs/database-setup.md`.

## Project Author

Jasmine Joseph

MCA Project
