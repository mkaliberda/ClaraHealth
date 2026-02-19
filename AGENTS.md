# AI Agent Instructions

This file provides context for AI assistants working on this Django project.

## Project Type

Django 5.x web application with PostgreSQL and Django REST Framework.

## Architecture

- **Framework**: Django 5.1.8
- **Database**: PostgreSQL 16 (Docker container)
- **API**: Django REST Framework
- **Environment**: python-dotenv for configuration

## Key Files

- `server/server/settings.py` - Main configuration
- `server/server/urls.py` - URL routing
- `server/manage.py` - Management commands entry point
- `docker-compose.yml` - Database container
- `.env.dev` - Development environment variables

## Development Workflow

1. **Before any Django command**: `cd server` (manage.py is in server/ subdirectory)
2. **Database must be running**: `docker-compose up -d`
3. **Virtual environment**: Must be activated before running Python commands

## Common Commands

```bash
# Always run from project root
docker-compose up -d                    # Start DB
cd server && python manage.py migrate   # Run migrations
cd server && python manage.py runserver # Start server

# Testing
cd server && python manage.py test
```

## Code Conventions

- Follow PEP 8 style guide
- Use Django's coding style
- Keep settings in `.env.dev`, never hardcode secrets
- Use type hints where appropriate

## Testing

```bash
cd server
python manage.py test
```

No custom test configuration detected - using Django defaults.

## Linting/Formatting

Check if available:
- `ruff` - Fast Python linter
- `black` - Code formatter
- `flake8` - Style guide enforcement

If these commands fail, they are not installed.

## Important Notes

- The project uses a nested structure: `server/server/` for Django project
- `manage.py` is located in `server/manage.py`, not root
- Database runs in Docker, Django runs locally
- Always check `docker-compose ps` before debugging DB issues
- Environment variables are loaded from `.env.dev` via python-dotenv

## When Adding Features

1. Check `INSTALLED_APPS` in settings.py before creating new apps
2. Verify database migrations: `python manage.py showmigrations`
3. Test admin integration if adding models
4. Follow existing URL patterns in `server/urls.py`
