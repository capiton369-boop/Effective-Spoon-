# Supply Chain Management System - Setup Guide

## Project Overview
This is a modern Supply Chain Management System (CMS) built with:
- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **Deployment**: Docker & Docker Compose

## Project Structure

```
Effective-Spoon-/
├── backend/
│   ├── app/
│   │   ├── models/          # SQLAlchemy ORM models
│   │   ├── schemas/         # Pydantic validation schemas
│   │   ├── routes/          # API endpoints
│   │   ├── services/        # Business logic services
│   │   └── database/        # Database configuration
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment variables template
│   └── main.py              # FastAPI application entry point
├── frontend/                # Frontend application (to be implemented)
├── Dockerfile               # API container configuration
├── docker-compose.yml       # Multi-container orchestration
└── .gitignore              # Git ignore rules
```

## Features Implemented

### 1. Inventory Tracking
- Create, Read, Update, Delete (CRUD) operations
- Track products by SKU
- Manage quantity and pricing
- Supplier association
- Location tracking
- Timestamps for audit trail

### 2. Supplier Management
- Supplier information storage
- Contact details
- Geographic information
- Active/inactive status

## Getting Started

### Prerequisites
- Docker and Docker Compose installed
- Python 3.11+ (for local development)
- Git

### Local Development Setup

1. **Clone the repository**
```bash
cd /workspaces/Effective-Spoon-
```

2. **Create environment file**
```bash
cp backend/.env.example backend/.env
```

3. **Install dependencies**
```bash
cd backend
pip install -r requirements.txt
```

4. **Set up database**
```bash
# Run migrations (when alembic is fully configured)
# alembic upgrade head
```

5. **Run development server**
```bash
cd ..
python -m uvicorn backend.main:app --reload
```

The API will be available at http://localhost:8000

### Docker Deployment

1. **Build and run containers**
```bash
docker-compose up --build
```

2. **Access the application**
- API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Alternative docs: http://localhost:8000/redoc

3. **Stop containers**
```bash
docker-compose down
```

## API Endpoints

### Health Check
- `GET /` - API status
- `GET /health` - Health check

### Inventory Management
- `POST /api/inventory/` - Create inventory item
- `GET /api/inventory/` - List all inventory items
- `GET /api/inventory/{id}` - Get specific item
- `PUT /api/inventory/{id}` - Update inventory item
- `DELETE /api/inventory/{id}` - Delete inventory item

## Environment Variables

Create a `.env` file in the `backend/` directory:

```
DATABASE_URL=postgresql://user:password@db:5432/supply_chain_db
ENVIRONMENT=development
SECRET_KEY=your-secret-key-here
```

## Next Steps

1. **Frontend Development**
   - Create React/Vue/Angular dashboard in `frontend/` directory
   - Integrate with API endpoints

2. **Additional Features**
   - Order management
   - Payment/Transaction processing
   - Reporting & Analytics
   - Real-time tracking
   - User authentication & authorization

3. **Testing**
   - Unit tests
   - Integration tests
   - API tests with pytest

4. **Deployment**
   - CI/CD pipeline setup
   - Cloud deployment configuration
   - Production hardening

## API Documentation

Once the API is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Support & Contribution

For issues or feature requests, please create an issue in the repository.

---

**Version**: 1.0.0  
**Created**: 2026-05-11
