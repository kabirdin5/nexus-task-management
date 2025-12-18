# Nexus (CSC3131 DEVOPS)

Nexus is a three-tier web application built with Flask, PostgreSQL, and Docker, implementing DevOps principles including CI/CD, Maintainability, Scalability, Observability, and Security.

## Table of Contents

- [Quick Start](#quick-start)
- [Prerequisites](#prerequisites)
- [Environment Variables](#environment-variables)
- [Development Workflow](#development-workflow)
- [Project Structure](#project-structure)
- [CI/CD Pipeline](#cicd-pipeline)
- [Deployment](#deployment)
- [Evidence of DevOps Requirements](#evidence-of-devops-requirements)

## Quick Start

### Start the application (with 3 Flask instances for load balancing):

```bash
docker compose up --build --scale server=3
```

Access the application at: **http://localhost:8080/**

### Stop all services:

```bash
docker-compose down
```

## Things You Need

- **Docker** and **Docker Compose** installed
- **Git** for version control
- **GitHub account** (for CI/CD pipeline access)

## Environment Variables

The application uses environment variables for configuration. For local development, these are set in `docker-compose.yml`:

- **SECRET_KEY**: Flask session secret key (set in docker-compose.yml for local dev)
- **DEV_DATABASE_URL**: PostgreSQL connection string for local development
- **DATABASE_URL**: Production database connection (used in Azure)
- **FLASK_ENV**: Set to `development` for local development

**Note**: DATABASE_URL and SECRET_KEY are configured in Azure Web App's Application Settings.

## Development Workflow

### Making Changes

1. Edit code in your IDE
2. Rebuild containers to see changes:
   ```bash
   docker-compose down
   docker compose up --build --scale server=3
   ```
3. Test locally at http://localhost:8080/
4. Check logs in the terminal where Docker is running

### Testing Changes Locally

- **Frontend changes**: Edit files in `frontend/static/` or `frontend/templates/`, rebuild containers
- **Backend changes**: Edit files in `server/`, rebuild containers
- **Database changes**: Modify `server/models.py`, rebuild containers (tables auto-create on first run)

### Running Linting Locally

Before pushing code, run linting to catch issues:

```bash
cd server
pip install flake8 black
python3 -m black .
python3 -m flake8 . --max-line-length=88 --extend-ignore=E203,W503
```

### Viewing Logs

- **Local development**: Logs appear in the terminal where `docker compose up` is running
- **Production**: View logs in Log Stream on Azure Web App

## Project Structure

```
CSC3131_230178951_2025-26/
├── .github/             # CI/CD pipeline configuration
│   └── workflows/
│       └── pipeline.yml 
├── frontend/
│   ├── static/
│   │   ├── css/
│   │   ├── js/          # JavaScript files
│   │   └── images/
│   └── templates/       # HTML templates
│       ├── auth/        # Login/register pages
│       ├── projects/    # Project management pages
│       └── tasks/       # Task management pages
├── server/
│   ├── app.py           # Flask application entry point
│   ├── models.py        # Database models
│   ├── auth/            # Authentication routes
│   ├── projects/        # Projects routes
│   ├── tasks/           # Tasks routes
│   └── requirements.txt # Python dependencies
├── docker-compose.yml   # Local development orchestration
├── Dockerfile           # Container image definition
└── nginx.conf           # Nginx reverse proxy configuration
```

### Key Files Explained

- **`server/app.py`**: Main Flask app, registers blueprints, sets up database
- **`server/models.py`**: Database models (User, Project, Task)
- **`server/auth/routes.py`**: Authentication routes (login, register, logout)
- **`server/projects/routes.py`**: Project CRUD operations
- **`server/tasks/routes.py`**: Task CRUD operations
- **`docker-compose.yml`**: Defines 3 services: Flask server, Nginx, PostgreSQL
- **`nginx.conf`**: Load balancing configuration (round-robin)


## CI/CD Pipeline

The project uses GitHub Actions for automated testing and deployment.

### What happens on push:

1. **Linting**: Flake8 checks Python code style
2. **Docker Build**: Tests that the Docker image builds successfully
3. **Frontend Checks**: Validates frontend file structure
4. **Integration Test**: Tests Docker Compose configuration

### What happens on push to main:

1. All CI checks above run first
2. **Deployment Build**: Builds and pushes Docker image to Docker Hub
3. **Deploy**: Automatically deploys to Azure Web App

**Important**: Pull requests are tested but **not deployed**. Only pushes to `main` trigger deployment.

### Viewing Pipeline Status

- Go to GitHub → Actions tab
- Click on a workflow run to see detailed logs

## Deployment

### Production Deployment

Deployment is **fully automated** when code is pushed to `main`:

1. GitHub Actions builds Docker image
2. Image pushed to Docker Hub with commit SHA tag
3. Azure Web App pulls new image and restarts automatically

### Checking Deployment Status

- **GitHub**: Actions tab shows pipeline progress
- **Live Site**: Check https://kabirdin-nexus-app-3713.azurewebsites.net

## Evidence of DevOps Requirements

### Continuous Integration

- Automated linting and testing on every push/PR via GitHub Actions
- Pipeline defined in `.github/workflows/pipeline.yml`

### Continuous Deployment

- Automatic deployment to Azure on main branch merges
- No manual intervention required

### Maintainability

- Modular Blueprint architecture (auth, projects, tasks)
- Comprehensive code comments throughout codebase
- Clear project structure and separation of concerns

### Scalability

- Horizontal scaling with Docker Compose (`--scale server=3`)
- Nginx load balancing
- Azure auto-scaling capabilities in production

### Observability

- Structured logging to stdout using `StreamHandler`
- Azure Log Stream integration for real-time log viewing
- Module-specific loggers (`app`, `auth`, `projects`, `tasks`)

### Security

- Password hashing using `werkzeug.security`
- Session management with Flask-Login
- XSS prevention via `escapeHtml` function
- Environment variables for sensitive data (not hardcoded)



## **Note:** ReadMe structure is AI generated