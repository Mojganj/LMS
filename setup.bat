@echo off
echo 🚀 Setting up AI-Powered LMS...

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed. Please install Docker Desktop first.
    echo 📥 Download from: https://www.docker.com/products/docker-desktop/
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Node.js is not installed. Please install Node.js first.
    echo 📥 Download from: https://nodejs.org/
    pause
    exit /b 1
)

echo ✅ Prerequisites check passed!

REM Create necessary directories
echo 📁 Creating directories...
if not exist "uploads" mkdir uploads
if not exist "logs" mkdir logs
if not exist "monitoring\grafana\dashboards" mkdir monitoring\grafana\dashboards
if not exist "monitoring\grafana\datasources" mkdir monitoring\grafana\datasources
if not exist "nginx\ssl" mkdir nginx\ssl

REM Create database initialization script
echo 📊 Setting up database...
(
echo -- Initialize LMS Database
echo CREATE DATABASE lms_db;
echo CREATE USER lms_user WITH PASSWORD 'lms_password';
echo GRANT ALL PRIVILEGES ON DATABASE lms_db TO lms_user;
echo.
echo -- Create extensions
echo \c lms_db;
echo CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
echo CREATE EXTENSION IF NOT EXISTS "pg_trgm";
echo CREATE EXTENSION IF NOT EXISTS "btree_gin";
) > scripts\init-db.sql

REM Create Nginx configuration
echo 🌐 Setting up Nginx...
(
echo events {
echo     worker_connections 1024;
echo }
echo.
echo http {
echo     upstream backend {
echo         server backend:8000;
echo     }
echo.
echo     upstream frontend {
echo         server frontend:3000;
echo     }
echo.
echo     server {
echo         listen 80;
echo         server_name localhost;
echo.
echo         # Frontend
echo         location / {
echo             proxy_pass http://frontend;
echo             proxy_set_header Host $host;
echo             proxy_set_header X-Real-IP $remote_addr;
echo             proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
echo             proxy_set_header X-Forwarded-Proto $scheme;
echo         }
echo.
echo         # Backend API
echo         location /api/ {
echo             proxy_pass http://backend/api/;
echo             proxy_set_header Host $host;
echo             proxy_set_header X-Real-IP $remote_addr;
echo             proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
echo             proxy_set_header X-Forwarded-Proto $scheme;
echo         }
echo.
echo         # WebSocket support
echo         location /ws/ {
echo             proxy_pass http://backend/ws/;
echo             proxy_http_version 1.1;
echo             proxy_set_header Upgrade $http_upgrade;
echo             proxy_set_header Connection "upgrade";
echo             proxy_set_header Host $host;
echo             proxy_set_header X-Real-IP $remote_addr;
echo             proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
echo             proxy_set_header X-Forwarded-Proto $scheme;
echo         }
echo     }
echo }
) > nginx\nginx.conf

REM Create Prometheus configuration
echo 📈 Setting up monitoring...
(
echo global:
echo   scrape_interval: 15s
echo   evaluation_interval: 15s
echo.
echo rule_files:
echo   # - "first_rules.yml"
echo   # - "second_rules.yml"
echo.
echo scrape_configs:
echo   - job_name: 'prometheus'
echo     static_configs:
echo       - targets: ['localhost:9090']
echo.
echo   - job_name: 'lms-backend'
echo     static_configs:
echo       - targets: ['backend:8000']
echo     metrics_path: '/metrics'
echo     scrape_interval: 30s
echo.
echo   - job_name: 'lms-frontend'
echo     static_configs:
echo       - targets: ['frontend:3000']
echo     metrics_path: '/api/metrics'
echo     scrape_interval: 30s
) > monitoring\prometheus.yml

REM Create Grafana datasource
(
echo apiVersion: 1
echo.
echo datasources:
echo   - name: Prometheus
echo     type: prometheus
echo     access: proxy
echo     url: http://prometheus:9090
echo     isDefault: true
echo     editable: true
) > monitoring\grafana\datasources\prometheus.yml

echo ✅ Configuration files created!

REM Check if .env file exists and has API keys
echo 🔑 Checking environment configuration...
findstr /C:"OPENAI_API_KEY" .env >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️  WARNING: Please edit .env file and add your API keys:
    echo    - OPENAI_API_KEY=your-openai-api-key
    echo    - ANTHROPIC_API_KEY=your-anthropic-api-key
    echo    - PINECONE_API_KEY=your-pinecone-api-key
    echo    - PINECONE_ENVIRONMENT=your-pinecone-environment
    echo.
    echo 📝 Edit .env file now? (y/n)
    set /p choice="Enter your choice: "
    if /i "%choice%"=="y" (
        notepad .env
    )
)

echo 🐳 Building and starting Docker containers...
docker-compose down --remove-orphans
docker-compose build --no-cache
docker-compose up -d

echo ⏳ Waiting for services to start...
timeout /t 30 /nobreak >nul

echo 🔍 Checking service health...

REM Check PostgreSQL
docker-compose exec -T postgres pg_isready -U lms_user -d lms_db >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ PostgreSQL is ready
) else (
    echo ❌ PostgreSQL is not ready
)

REM Check Redis
docker-compose exec -T redis redis-cli ping >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Redis is ready
) else (
    echo ❌ Redis is not ready
)

echo.
echo 🎉 Setup completed!
echo.
echo 📱 Access Points:
echo    Frontend: http://localhost:3000
echo    Backend API: http://localhost:8000
echo    API Docs: http://localhost:8000/docs
echo    Grafana: http://localhost:3001 (admin/admin)
echo    Prometheus: http://localhost:9090
echo.
echo 👤 Default Admin Credentials:
echo    Email: admin@lms.com
echo    Password: admin123
echo.
echo 🛠️ Useful Commands:
echo    View logs: docker-compose logs -f
echo    Stop services: docker-compose down
echo    Restart services: docker-compose restart
echo.
pause



