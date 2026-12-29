# HouseMatching

Never Go Broker: buying and selling apartments without an agent.

## Running the project

1. Install Docker Desktop and start it.
2. Clone the repository and enter its folder.
3. Create a file named `.env` in the main folder with the Supabase connection string (Connect > Session pooler):

   ```
   DATABASE_URL=postgresql://postgres.<project-ref>:<password>@<pooler-host>:5432/postgres
   ```

   Each team member keeps this file locally. It is not uploaded to Git.
4. Run:

   ```
   docker compose up --build
   ```

5. Open http://localhost:3000

## Pull request policy

- Each team member works on a separate branch.
- Code enters `main` only through a pull request approved by the team leader.
