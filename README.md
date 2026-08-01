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

Project 2 had raw sqlite3 queries inline in every route handler.
Project 3 introduces a PostgresRepository class
(repository/postgres_repository.py) that owns all database
access. app.py imports it and calls its methods — no SQL
anywhere in the routes. Switching storage backends in future
requires changing one instantiation line.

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
