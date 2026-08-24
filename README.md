# Dev Container Development

This repository is set up for VS Code Dev Containers. A dev container lets you open the project in a Docker-based development environment where the editor, language tools, dependencies, and supporting services run in a repeatable container instead of your host machine.

## What Dev Container Development Means

Dev Container development keeps the project environment versioned with the code. When you open the repository in VS Code, the container definition tells VS Code how to build the image, which services to start, which extensions to install, and which folders to mount.

For this project, the flow is:

1. VS Code reads [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json).
2. That file points to [dev-docker-compose.yml](dev-docker-compose.yml) and [.devcontainer/docker-compose.yml](.devcontainer/docker-compose.yml).
3. Docker builds the app container from [Dockerfile-DevTeam](Dockerfile-DevTeam).
4. The app container mounts the workspace and connects to local services like PostgreSQL and Redis.

## How to Enable It

1. Install Docker Desktop or Docker Engine and make sure Docker is running.
2. Install the VS Code Dev Containers extension.
3. Open this repository in VS Code.
4. Run the command `Dev Containers: Reopen in Container`.
5. Wait for the image build and service startup to complete.

If VS Code asks which configuration to use, select the repository’s `.devcontainer` folder.

### Install Docker And Docker Compose

If Docker is not installed on your machine, install Docker and Docker Compose first. On most Linux systems, Docker Engine includes the `docker` CLI and Compose v2 as `docker compose`. On desktop systems, install Docker Desktop or your platform’s supported Docker package from the official Docker documentation.

After installation, verify the tools are available:

```bash
docker --version
docker compose version
```

If either command fails, install or repair Docker before opening the repository in a dev container.

### Add Your User To The Docker Group

If you see permission errors when running Docker commands, add your user to the `docker` group:

```bash
sudo usermod -aG docker $USER
```

Then sign out and sign back in, or restart the machine, so the new group membership takes effect. Confirm it worked with:

```bash
groups
```

If you still do not have permission to access Docker after that, check with your IT team or system administrator. Some managed environments require central approval before Docker access is granted.

## Required Extensions And Tools

The dev container installs the editor extensions listed in [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json). The current setup includes Python tooling, linting and formatting support, Git integration, Docker tools, markdown support, and API testing tools.

The container image in [Dockerfile-DevTeam](Dockerfile-DevTeam) also installs system packages commonly needed for Python development and database connectivity, including build tools, `libpq-dev`, `unixodbc`, Redis, and other libraries required by local packages.

You will still need these host-side tools:

1. Docker
2. VS Code
3. The VS Code Dev Containers extension

## Creating dev-docker-compose.yml

The repository keeps a sample template in [sample-dev-docker-compose.yml](sample-dev-docker-compose.yml). To create the active dev compose file:

1. Copy [sample-dev-docker-compose.yml](sample-dev-docker-compose.yml) to [dev-docker-compose.yml](dev-docker-compose.yml).
2. Fill in the placeholder values for database credentials, pgAdmin credentials, and app environment variables.
3. Keep the service names aligned with [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json), especially the app service name.
4. Make sure the host port mappings do not conflict with services already running on your machine.

The sample compose file is meant to be a starting point. It defines the Redis, PostgreSQL, pgAdmin, and app services used by the dev container.

Update these placeholder values in [sample-dev-docker-compose.yml](sample-dev-docker-compose.yml) before using it as [dev-docker-compose.yml](dev-docker-compose.yml):

1. PostgreSQL service values: `POSTGRES_USER`, `POSTGRES_PASSWORD`, `DATABASE_NAME`, `DATABASE_USER`, `DATABASE_PASSWORD`
2. pgAdmin values: `PGADMIN_DEFAULT_EMAIL`, `PGADMIN_DEFAULT_PASSWORD`
3. App database connection values: `POSTGRES_SERVER`, `POSTGRES_PORT`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DATABASE`, `POSTGRES_APP_USERNAME`, `POSTGRES_APP_PASSWORD`, `POSTGRES_APP_DATABASE`
4. App build arguments: `USER_NAME`, `USER_DISP_NAME`, `USER_EMAIL`, `USER_ID`, `GROUP_ID`
5. Any exposed ports if your local machine already uses `5434`, `6380`, `8087`, `8091`, `8092`, or `8093`

The app service build arguments let the container create a user that matches your local account, which prevents file permission problems on mounted folders.

## What Dockerfile-DevTeam Does

[Dockerfile-DevTeam](Dockerfile-DevTeam) is the development image used by the app container. Its purpose is to create a repeatable environment for local development rather than a production runtime image.

It does the following:

1. Starts from `python:3.12`.
2. Installs build dependencies and native libraries needed by Python packages and database drivers.
3. Accepts build arguments such as user ID, group ID, display name, and email so the container user can match your host user.
4. Creates the non-root `appuser` account.
5. Sets up Git identity for commits made inside the container.
6. Installs `uv` for Python package management.
7. Exposes the common application ports used by the project.

The build arguments are passed from the app service in [dev-docker-compose.yml](dev-docker-compose.yml). That is how the container creates an environment that matches the local developer account and avoids permission issues on mounted files.

To get the values for `USER_ID` and `GROUP_ID` on Linux, run:

```bash
id -u
id -g
```

Use the current username for `USER_NAME`, and set `USER_DISP_NAME` and `USER_EMAIL` to the name and email you want Git to use inside the container.

## Local Database Volume Folders

The database services mount host folders from `local_dbdata/` so data persists between container restarts. Create the folders before starting the containers:

```bash
mkdir -p local_dbdata/dev/postgres
mkdir -p local_dbdata/dev/mysql
mkdir -p local_dbdata/dev/mssql/data local_dbdata/dev/mssql/log local_dbdata/dev/mssql/secrets
```

If the database container cannot write to the mounted folders, adjust permissions for local development:

```bash
sudo chmod -R 777 local_dbdata/dev
```

## PostgreSQL Init Script

The file [database/postgres_database/setup_scripts/01-init.sh](database/postgres_database/setup_scripts/01-init.sh) is mounted into the official Postgres image as an initialization script. Docker runs it automatically the first time the Postgres data directory is created.

This script uses the Postgres admin credentials from `POSTGRES_USER` and `POSTGRES_PASSWORD`, then creates the application database and the application database user using these compose values:

1. `DATABASE_NAME`
2. `DATABASE_USER`
3. `DATABASE_PASSWORD`

It also creates a test database named `test_${DATABASE_NAME}` and grants the application user access to both databases. If you wipe `local_dbdata/dev/postgres`, the container will run the init script again on the next startup.

## Debugging Dev Container Launch Errors

If the container does not start, check these common failure points first:

1. Docker is not running or does not have permission to access the workspace.
2. The `dev-docker-compose.yml` file is missing, renamed, or out of sync with [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json).
3. The app service name in compose does not match the `service` setting in [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json).
4. The `local_dbdata/dev/...` folders are missing or not writable.
5. A host port such as `5434`, `6380`, `8087`, `8091`, `8092`, or `8093` is already in use.
6. Build arguments like user name, email, UID, or GID are blank or invalid.
7. A base image or package install step fails during the [Dockerfile-DevTeam](Dockerfile-DevTeam) build.

Useful checks:

1. Run `docker compose -f dev-docker-compose.yml config` to validate the compose file.
2. Run `docker compose -f dev-docker-compose.yml logs -f` to inspect service output.
3. Rebuild the container with `Dev Containers: Rebuild and Reopen in Container`.
4. Open the VS Code Dev Containers output channel for the exact build error.

If the app container starts but the editor cannot connect, verify that the workspace folder is mounted correctly and that the app service is still running.

## How to Use GitHub Copilot Effectively

Ground every answer in real context, not guesses.

Copilot auto-searches your workspace, but vague prompts get vague (sometimes hallucinated) results. This step is about how you feed it context so it's answering from your actual code, not pattern-matching to a generic FastAPI/React tutorial it's seen a thousand times.

Habits to adopt:

- Reference things explicitly, not descriptively.
  - Weak: "look at the user service and the auth router"
  - Strong: `#file:app/services/user_service.py` and `#file:app/api/v1/auth/routes.py`
- You can also use `#<symbol>` to point at a specific function/class, and `#folder:app/tasks` when the task spans a whole directory (e.g. Celery tasks).
- Open the relevant files before asking cross-cutting questions. For something like "how does a JWT issued in FastAPI get validated and used on the React side," open the JWT dependency, the auth router, and the React auth context/hook before asking. Active open files are context Copilot has direct access to - it doesn't have to guess which ones matter.
- Close unrelated files. Every open tab is context it has to sift through (and pay tokens for). If you've been debugging a Celery task and now switch to a frontend component question, close the Celery files first.
- For "does this pattern exist elsewhere" questions, ask directly instead of assuming. For example: "Search the codebase - do we already have a repository class for orders, or should I create one?" This uses Copilot's actual search instead of it guessing based on the one file you have open.
- Give it the error, not a description of the error. For debugging (async SQLAlchemy issues, Celery retries, etc.), paste the actual traceback/log line. A paraphrased "it's throwing some database error" makes it guess at the exception type - the real stack trace tells it exactly what broke.

### Use Copilot Spaces for Standing Context

This is for the context that's true every session but too long to retype each time - your Alembic migration policy, Celery idempotency rules, API versioning convention, which service owns which domain. Without a Space, you either re-explain this every chat (wastes tokens) or skip it (Copilot guesses).

**How to set one up:**

1. In Copilot Chat, create a new **Space** (available in Copilot Chat on github.com and in VS Code's Copilot Chat panel).
2. Add to it:

    - Key files it should always have visibility into (e.g. your `docker-compose.yml`, a core `models/base.py`, the Celery app config) - not the whole repo, just the files that define patterns everything else follows.
    - Free-text instructions for things too situational for `copilot-instructions.md` - e.g. "we're mid-migration from Pandas to Polars, new code should use Polars but don't touch working Pandas code unless asked."
    - Optionally, relevant docs/specs (an API design doc, a DB schema doc) if you have them.

3. When starting a chat for work in that domain, select the Space instead of a blank chat.

### Separate Chat Threads by Concern

Simple but easy to skip under time pressure, and it directly affects both hallucination risk and token cost.

**The problem it prevents:** if you debug a Celery retry issue, then immediately ask about a React form validation bug in the *same* thread, Copilot still has the Celery conversation in its context window on the next turn. Best case, that's wasted tokens carrying irrelevant history. Worse case, it starts blending unrelated code paths - e.g. suggesting a retry pattern in frontend code, or referencing a variable name from the Celery discussion that doesn't exist in the React file.

**How to apply it:**

1. **New thread per task/bug**, not per day. A thread should map to one feature, one bug, or one plan - not "everything I did today."
2. **Don't reuse a debugging thread for follow-on feature work**, even if it's in the same file. The accumulated back-and-forth of a debugging session (failed attempts, wrong hypotheses, pasted stack traces) is dead weight once the bug's fixed - carrying it into new work costs tokens and can bias the next answer toward the old problem.
3. **When a thread gets long and starts feeling slow/expensive**, that's a signal to start a fresh one and re-paste just what's currently relevant (e.g. "continuing from the plan we agreed on: implement step 3") rather than let it keep growing.
4. If you're deep in a single large feature across many sessions, lean on **Step 5's Space** for the standing context instead of a single sprawling thread - that keeps each session's actual context window smaller.

### Step 7: Verify, Don't Trust - Especially Celery/Async/DB Code

This is the last step, and it's the safety net for everything before it. Even with good instructions, a solid plan, and the right context open, Copilot can still produce code that *looks* right but is wrong in ways that only show up under concurrency or across migrations - because those failure modes aren't visible in the diff itself.

**Where this risk concentrates in your stack specifically:**

- **Celery task retries** - a task that looks idempotent but isn't (e.g. it increments a counter or sends an email on every retry, not just the first attempt)
- **Async SQLAlchemy sessions** - session reuse across `await` boundaries, or a session opened in one task/request and leaked into another concurrent one
- **Alembic migration ordering** - an autogenerated migration that's correct in isolation but conflicts with another pending migration, or silently drops a constraint
- **Race conditions** - two Celery workers processing the same row, or a FastAPI endpoint reading data that a queued task is about to change

**How to apply this as a habit:**

1. After accepting a plan or diff touching any of the above, explicitly ask: *"What could go wrong here if two Celery workers pick up related tasks at the same time?"* or *"Walk through what happens if this endpoint is hit while the migration hasn't run yet."* Make it reason about the failure mode out loud before you trust the code.
2. Treat any generated migration as a *draft to review*, never auto-apply. Read the actual SQL it generates (`alembic upgrade --sql`) for anything touching an existing table with data in it.
3. For new Celery tasks, write (or ask it to write) a test that calls the task twice with the same input and asserts the outcome is the same - that directly tests the idempotency claim instead of trusting the comment that says it's idempotent.
4. If a bug is hard to reproduce (intermittent, timing-dependent), don't accept the first plausible-sounding explanation - ask it to list 2-3 possible causes ranked by likelihood, then verify the top one against logs/traces before fixing.

