# Quick Setup Guide

## Prerequisites

Make sure you have installed:
- Python 3.10+
- Node.js 18+
- PostgreSQL 14+
- Redis 7+

## Step-by-Step Setup

### 1. Database Setup

```bash
# Create PostgreSQL database
createdb pricetracker

# Or using psql:
psql -U postgres
CREATE DATABASE pricetracker;
\q
```

### 2. Redis Setup

```bash
# Install Redis (macOS)
brew install redis
brew services start redis

# Install Redis (Linux)
sudo apt-get install redis-server
sudo systemctl start redis

# Or use Docker:
docker run -d -p 6379:6379 redis:7
```

### 3. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your database credentials

# Start backend server
uvicorn app.main:app --reload
```

In separate terminals:

```bash
# Start Celery worker
cd backend
source venv/bin/activate
celery -A app.tasks.celery_app worker --loglevel=info

# Start Celery beat
cd backend
source venv/bin/activate
celery -A app.tasks.celery_app beat --loglevel=info
```

### 4. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

## Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## First Steps

1. Register a new account at http://localhost:3000/register
2. Login with your credentials
3. Add a product URL (Amazon, eBay, or Walmart)
4. Wait for price checks (runs every 30 minutes)
5. Receive email alerts when prices drop!

## Troubleshooting

### Database Connection Error
- Check PostgreSQL is running: `pg_isready`
- Verify DATABASE_URL in .env file
- Ensure database exists: `psql -l | grep pricetracker`

### Redis Connection Error
- Check Redis is running: `redis-cli ping`
- Should return: `PONG`
- Verify REDIS_URL in .env file

### Celery Tasks Not Running
- Ensure Redis is running
- Check Celery worker logs for errors
- Verify CELERY_BROKER_URL in .env

### Frontend Can't Connect to Backend
- Verify backend is running on port 8000
- Check CORS settings in backend/app/main.py
- Verify VITE_API_URL in frontend/.env (if using)

## Production Deployment

For production, use:
- Docker Compose (see docker-compose.yml)
- Or deploy backend and frontend separately
- Set proper environment variables
- Use production database and Redis instances
- Configure proper CORS origins
- Set up SSL/HTTPS


