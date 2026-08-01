# Flyrank Project 3 — Postgres Migration

## Stack
- Flask (Python)
- PostgreSQL 15 (Docker)
- psycopg2-binary
- docker-compose

## How to run
```bash
docker compose up --build -d
```

That single command starts both the database and the app.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/ping` | Health check |
| GET | `/info` | Project info |
| GET | `/tasks` | List all tasks |
| GET | `/tasks/<id>` | Get a single task |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/<id>` | Update a task |
| DELETE | `/tasks/<id>` | Delete a task |

## Architecture Note

Project 2 had no repository layer — all SQL was written inline
inside Flask route handlers. There was no interface to preserve.

Project 3 does two things at once:
1. Introduces the repository pattern: all database access now
   lives in PostgresRepository (repository/postgres_repository.py)
2. Migrates from SQLite to Postgres

Because the pattern did not exist in Project 2, routes had to
change — they now call repo methods instead of executing SQL
directly. The business logic (status codes, JSON shapes, error
handling) is identical to Project 2.

To verify the architecture works: swapping PostgresRepository
for any other storage backend requires changing one line in
app.py (the instantiation). Routes and logic stay untouched.
That is the claim this assignment is meant to prove, and it holds.

## Persistence Proof

Tested by:
1. POST /tasks to create a row (confirmed 201 + id returned)
2. docker compose down (killed both containers)
3. docker compose up -d (restarted stack)
4. GET /tasks — row still present (Postgres volume survived restart)

## Known limitation

.env DATABASE_URL points to localhost:5432 (for local reference).
docker-compose.yml overrides DB_HOST=db and DATABASE_URL to
use the db service name. A non-Docker local run would need
.env updated to real local credentials.
