# 🚀 Quick Start Guide

## Prerequisites Installation

### 1. Install Docker Desktop
1. Go to https://www.docker.com/products/docker-desktop/
2. Download Docker Desktop for Windows
3. Run the installer and follow the setup wizard
4. Enable WSL 2 when prompted
5. Restart your computer

### 2. Install Node.js (Optional - for development)
1. Go to https://nodejs.org/
2. Download and install the LTS version
3. Verify installation by opening a new terminal and running: `node --version`

## 🎯 Method 1: Automated Setup (Recommended)

### Step 1: Run the setup script
```bash
# Double-click setup.bat or run in terminal:
setup.bat
```

### Step 2: Configure API Keys
Edit the `.env` file and add your API keys:
```bash
# Required for AI features
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_ENVIRONMENT=your-pinecone-environment

# Optional - for email notifications
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### Step 3: Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Grafana Dashboard**: http://localhost:3001 (admin/admin)
- **Prometheus**: http://localhost:9090

**Default Admin Login:**
- Email: admin@lms.com
- Password: admin123

## 🎯 Method 2: Manual Setup

### Step 1: Install Prerequisites
```bash
# Install Docker Desktop (see above)
# Install Node.js (see above)
```

### Step 2: Setup Environment
```bash
# Copy environment file
copy env.example .env

# Edit .env file with your API keys
notepad .env
```

### Step 3: Start Services
```bash
# Build and start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f
```

### Step 4: Run Database Migrations
```bash
# Run migrations
docker-compose exec backend alembic upgrade head

# Create superuser
docker-compose exec backend python -c "
from app.core.database import SessionLocal
from app.models.user import User
from app.core.auth import get_password_hash
import uuid

db = SessionLocal()
try:
    superuser = db.query(User).filter(User.email == 'admin@lms.com').first()
    if not superuser:
        superuser = User(
            id=uuid.uuid4(),
            email='admin@lms.com',
            hashed_password=get_password_hash('admin123'),
            first_name='Admin',
            last_name='User',
            role='super_admin',
            is_active=True,
            is_verified=True
        )
        db.add(superuser)
        db.commit()
        print('Superuser created: admin@lms.com / admin123')
    else:
        print('Superuser already exists')
finally:
    db.close()
"
```

## 🎯 Method 3: Development Mode (Without Docker)

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Redis 6+

### Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Setup database
# Create PostgreSQL database and user
# Update DATABASE_URL in .env

# Run migrations
alembic upgrade head

# Start backend
uvicorn app.main:app --reload
```

### Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

## 🔧 Troubleshooting

### Common Issues

#### 1. Docker not starting
```bash
# Restart Docker Desktop
# Check if WSL 2 is enabled
# Run as administrator if needed
```

#### 2. Port conflicts
```bash
# Check if ports are in use
netstat -an | findstr :3000
netstat -an | findstr :8000

# Stop conflicting services or change ports in docker-compose.yml
```

#### 3. Database connection issues
```bash
# Check if PostgreSQL is running
docker-compose logs postgres

# Restart database
docker-compose restart postgres
```

#### 4. API key issues
```bash
# Make sure .env file has correct API keys
# Check if keys are valid and have proper permissions
```

### Useful Commands

```bash
# View all logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Restart specific service
docker-compose restart backend

# Stop all services
docker-compose down

# Stop and remove all data
docker-compose down -v

# Rebuild services
docker-compose build --no-cache
docker-compose up -d
```

## 📚 Next Steps

1. **Explore the Application**: Visit http://localhost:3000
2. **Check API Documentation**: Visit http://localhost:8000/docs
3. **Monitor Performance**: Visit http://localhost:3001 (Grafana)
4. **Read Documentation**: Check the `docs/` folder for detailed guides

## 🆘 Need Help?

- **Documentation**: Check `docs/` folder
- **API Reference**: http://localhost:8000/docs
- **Architecture**: See `docs/ARCHITECTURE.md`
- **Features**: See `docs/FEATURES.md`
- **Deployment**: See `docs/DEPLOYMENT.md`

## 🎉 Success!

If everything is running correctly, you should see:
- ✅ Frontend accessible at http://localhost:3000
- ✅ Backend API accessible at http://localhost:8000
- ✅ All Docker containers running
- ✅ Database connected
- ✅ Redis connected
- ✅ AI features working (with API keys)

Happy learning! 🚀






