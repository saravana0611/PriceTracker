# PriceTracker Backend

FastAPI backend for the PriceTracker application.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables (copy .env.example to .env)

3. Create database:
```bash
createdb pricetracker
```

4. Run the server:
```bash
uvicorn app.main:app --reload
```

5. Start Celery worker:
```bash
celery -A app.tasks.celery_app worker --loglevel=info
```

6. Start Celery beat:
```bash
celery -A app.tasks.celery_app beat --loglevel=info
```

## API Documentation

Once the server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc


