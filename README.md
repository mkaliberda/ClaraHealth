# Django Project

Django 5.x with PostgreSQL and Django REST Framework.

## Quick Start

```bash
# Setup
docker-compose up -d                    # Start PostgreSQL
cd server && python manage.py migrate   # Run migrations
python manage.py runserver              # Start dev server
```

## API Endpoints

- `GET /health/` - Service health check
- `GET /health/db/` - Database health check  
- `/admin/` - Django admin

## Project Structure

```
├── docker-compose.yml    # PostgreSQL container
├── requirements.txt      # Dependencies
├── .env.dev             # Environment variables
├── server/
│   ├── manage.py        # Django commands
│   └── server/          # Main project
│       ├── settings.py
│       ├── urls.py
│       └── views.py     # Health check views
└── AGENTS.md            # AI context
```

## Environment Variables

Copy `.env.example` to `.env.dev`:

```bash
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
POSTGRES_DB=django_db
POSTGRES_USER=django_user
POSTGRES_PASSWORD=django_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

## Commands

```bash
# Development
docker-compose up -d                    # Start DB
docker-compose down                     # Stop DB
cd server && python manage.py migrate   # Run migrations
python manage.py createsuperuser        # Create admin
python manage.py test                   # Run tests

# Database
docker-compose exec db psql -U django_user -d django_db
```

## AI Context

See `AGENTS.md` for AI assistant instructions and project conventions.
