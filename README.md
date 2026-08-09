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

