
# QueryWise Database Setup

## 1. Prerequisites

- Python
- PostgreSQL
- Git
- A virtual environment

## 2. Create the application database

Using a PostgreSQL administrator account, create:

```sql
CREATE DATABASE querywise_db;
```

## 3. Create database roles

Create two separate login roles:

```sql
CREATE ROLE querywise_app LOGIN;
CREATE ROLE querywise_migrator LOGIN;
```

Set a separate password for each role using pgAdmin's
Login/Group Roles properties.

Neither role should be a superuser or have permission
to create databases or other roles.

## 4. Configure database permissions

Connect to querywise_db as the PostgreSQL administrator.

Grant database access:

```sql
GRANT CONNECT ON DATABASE querywise_db
TO querywise_app, querywise_migrator;
```

Grant schema permissions:

```sql
GRANT USAGE ON SCHEMA public TO querywise_app;

GRANT USAGE, CREATE ON SCHEMA public
TO querywise_migrator;
```

Configure default privileges for tables created by
querywise_migrator:

```sql
ALTER DEFAULT PRIVILEGES FOR ROLE querywise_migrator
IN SCHEMA public
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES
TO querywise_app;

ALTER DEFAULT PRIVILEGES FOR ROLE querywise_migrator
IN SCHEMA public
GRANT USAGE, SELECT ON SEQUENCES
TO querywise_app;
```

These privileges allow the application to use tables
and sequences created by the migration account.

## 5. Configure environment variables

Copy `.env.example` to `.env` in the project root.

PowerShell:

```powershell
Copy-Item .env.example .env
```

Enter the actual database credentials in `.env`.

Never commit `.env` to GitHub.

## 6. Install dependencies

Activate the project virtual environment and run:

```powershell
pip install -r backend/requirements.txt
```

## 7. Run database migrations

Run:

```powershell
alembic upgrade head
```

Alembic uses querywise_migrator to create and update
database tables.

After the initial migration, connect as the PostgreSQL
administrator and revoke application access to the
internal Alembic version table:

```sql
REVOKE ALL ON TABLE public.alembic_version
FROM querywise_app;
```

## 8. Verify the setup

Run:

```powershell
alembic current
alembic check
python -m pytest backend/tests -v
```

The application and database tests should pass
before continuing development.
