# PriceTracker - Real-Time Price Tracking Platform

A modern, full-stack application for tracking product prices across multiple retailers with real-time alerts.

## 🚀 Features

- **Multi-Retailer Support**: Track products from Amazon, eBay, Walmart, Target, and Best Buy
- **Real-Time Monitoring**: Automatic price checks every 30 minutes
- **Smart Alerts**: Get notified via email when prices drop
- **Price History**: Visual charts showing price trends over time
- **User Dashboard**: Beautiful, modern interface to manage tracked products
- **Mobile Responsive**: Works perfectly on all devices

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **PostgreSQL** - Relational database
- **Redis** - Caching and task queue
- **Celery** - Background task processing
- **SQLAlchemy** - ORM
- **BeautifulSoup4** - Web scraping

### Frontend
- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Recharts** - Data visualization
- **Zustand** - State management
- **React Router** - Routing

## 📋 Prerequisites

- Python 3.10+
- Node.js 18+
- PostgreSQL 14+
- Redis 7+

## 🚀 Quick Start

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Create database:
```bash
createdb pricetracker
```

6. Run database migrations:
```bash
# The app will create tables automatically on first run
```

7. Start the backend server:
```bash
uvicorn app.main:app --reload
```

8. Start Celery worker (in a new terminal):
```bash
celery -A app.tasks.celery_app worker --loglevel=info
```

9. Start Celery beat (in another terminal):
```bash
celery -A app.tasks.celery_app beat --loglevel=info
```

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start development server:
```bash
npm run dev
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 🐳 Docker Setup

Alternatively, you can use Docker Compose:

```bash
docker-compose up -d
```

This will start:
- PostgreSQL database
- Redis
- Backend API
- Celery worker
- Celery beat

## 📁 Project Structure

```
PriceTracker/
├── backend/
│   ├── app/
│   │   ├── api/          # API routes
│   │   ├── models/       # Database models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── services/     # Business logic
│   │   ├── scrapers/     # Web scrapers
│   │   ├── tasks/        # Celery tasks
│   │   ├── utils/        # Utilities
│   │   └── main.py       # FastAPI app
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   ├── services/     # API services
│   │   ├── store/        # State management
│   │   ├── types/        # TypeScript types
│   │   └── App.tsx
│   └── package.json
│
└── README.md
```

## 🔑 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user

### Products
- `GET /api/products` - List user's products
- `POST /api/products` - Add new product
- `GET /api/products/{id}` - Get product details
- `PUT /api/products/{id}` - Update product
- `DELETE /api/products/{id}` - Delete product

### Alerts
- `GET /api/alerts` - List user's alerts

### User
- `GET /api/user/profile` - Get user profile

## 🎨 Features in Detail

### Product Tracking
- Add products by URL
- Automatic product information extraction
- Support for multiple retailers
- Configurable alert thresholds

### Price Monitoring
- Automatic price checks every 30 minutes
- Price history tracking
- Price change notifications
- Visual price charts

### User Management
- Secure authentication with JWT
- User profiles
- Product limits (10 free, unlimited premium)

## 🔒 Security

- JWT-based authentication
- Password hashing with bcrypt
- SQL injection prevention
- XSS protection
- CORS configuration

## 📝 Environment Variables

See `.env.example` for required environment variables.

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests (if configured)
cd frontend
npm test
```

## 📄 License

MIT License

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For support, email support@pricetracker.com or open an issue.

---

Built with ❤️ using FastAPI and React


