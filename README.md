# Django Feature Flag Platform

A starter REST API for managing feature flags, environments, and deterministic user targeting.

## Features
- Create and manage boolean feature flags.
- Separate environments (development, staging, production).
- Deterministic percentage rollout using a stable hash of flag key + subject.
- Optional allowlist targeting.
- Evaluation endpoint with a reason explaining the decision.
- Evaluation audit records.

## Stack
- Python 3.12+
- Django 6.1.4
- Django REST Framework
- SQLite by default; configure another Django database for deployment.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API
- `GET/POST /api/v1/flags/`
- `GET/PATCH/DELETE /api/v1/flags/{id}/`
- `GET/POST /api/v1/environments/`
- `POST /api/v1/evaluate/` with `{"flag_key":"new_checkout","environment":"production","subject":"user-123"}`

The evaluation endpoint returns `enabled`, `reason`, and the evaluated flag/environment. The starter currently uses the default DRF permissions; add authentication, tenant isolation, rate limiting, and operational safeguards before exposing it publicly.

## Notes
This repository is a starter implementation, not a production-hardened service. Database migrations are generated locally with `makemigrations`. Add automated tests and deployment configuration before production use.
