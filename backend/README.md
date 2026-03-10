## Backend Setup

### Prereqs

- Python 3.10+ (recommended: 3.12+)

### Create venv and install deps

```bash
cd backend
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

### Configure env

```bash
cd backend
cp .env.example .env
```

Optional: generate a fresh `SECRET_KEY`:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### Run migrations and start server (local Python)

```bash
cd backend
source .venv/Scripts/activate
python manage.py migrate
python manage.py runserver

### Run with Docker (optional, recommended)

From the project root (one level above `backend`):

```bash
docker compose up --build
```

This will start:
- Postgres on `localhost:5432` (service `db`)
- Django on `http://localhost:8000` (service `web`)

The `web` service runs migrations automatically before starting the dev server.
```

### Test health endpoint

- `GET http://localhost:8000/api/health/` should return JSON:
  - `{"status":"ok","env":"dev","version":"1.0.0"}`
