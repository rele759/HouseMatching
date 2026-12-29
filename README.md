# Never Go Broker

A web app for buying and selling apartments directly, without a real estate agent.

| Part | Technology |
| --- | --- |
| Frontend | React (Vite), served by nginx |
| Backend | Python, FastAPI |
| Database | Supabase (shared PostgreSQL in the cloud) |

```
├── frontend/            React app and Dockerfile
├── backend/             FastAPI server and Dockerfile
├── db/                  SQL for creating the tables
├── docker-compose.yml
├── .env.example         Template for .env
└── .env                 Local secrets, not in Git
```

## Running the project

Requires [Docker Desktop](https://www.docker.com/products/docker-desktop/) and Git.

1. Clone the repository and enter its folder.
2. Create your own `.env`: `cp .env.example .env`, then fill in `DATABASE_URL`. Share the value within the team privately, never through Git.
3. Build and start everything:

   ```
   docker compose up --build
   ```

4. Open http://localhost:3000. The page should say "Server and database connected".

API documentation: http://localhost:8000/docs. Stop with `Ctrl+C`, then `docker compose down`.

### Database setup (once for the whole team)

1. Create a project in [Supabase](https://supabase.com).
2. In the SQL Editor, run `db/schema.sql`.
3. Copy the **Session pooler** connection string from **Connect** into `.env`.

## Pull request policy

- Nobody pushes directly to `main`. Every change goes through a pull request.
- One branch per work item: `feature/<work-item-id>-<short-description>`, for example `feature/86-browse-apartments`.
- Every commit message includes `AB#<work-item-id>`; the pull request includes `Fixes AB#<work-item-id>`.
- At least one other team member approves before merging.
- The project must run with `docker compose up --build` before merging.
