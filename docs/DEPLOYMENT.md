# Deployment Guide

## Quick Start

### Prerequisites

- Docker and Docker Compose installed
- Git for cloning the repository
- Basic knowledge of command line operations

### 1. Clone and Setup

```bash
# Clone the repository
git clone <repository-url>
cd lms

# Copy environment file
cp env.example .env

# Edit environment variables
nano .env
```

### 2. Configure Environment Variables

Edit the `.env` file with your configuration:

```bash
# Required API Keys
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_ENVIRONMENT=your-pinecone-environment

# Database (default values work for Docker)
DATABASE_URL=postgresql://lms_user:lms_password@postgres:5432/lms_db
REDIS_URL=redis://:redis_password@redis:6379

# Security (change in production!)
SECRET_KEY=your-super-secret-key-change-in-production
```

### 3. Start the Application

```bash
# Make setup script executable
chmod +x scripts/setup.sh

# Run setup script
./scripts/setup.sh
```

The setup script will:
- Create necessary directories
- Build Docker images
- Start all services
- Run database migrations
- Create default admin user

### 4. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Grafana**: http://localhost:3001 (admin/admin)
- **Prometheus**: http://localhost:9090

**Default Admin Credentials:**
- Email: admin@lms.com
- Password: admin123

## Production Deployment

### 1. Environment Setup

#### Production Environment Variables

```bash
# Application
DEBUG=false
ENVIRONMENT=production

# Security (Generate strong keys!)
SECRET_KEY=your-production-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# Database (Use managed database)
DATABASE_URL=postgresql://user:password@your-db-host:5432/lms_prod

# Redis (Use managed Redis)
REDIS_URL=redis://:password@your-redis-host:6379

# AI Services (Required)
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_ENVIRONMENT=your-pinecone-environment

# Email (Required for notifications)
SMTP_HOST=smtp.your-provider.com
SMTP_PORT=587
SMTP_USERNAME=your-email@domain.com
SMTP_PASSWORD=your-email-password
EMAIL_FROM=noreply@yourdomain.com

# Monitoring
SENTRY_DSN=your-sentry-dsn

# CORS (Update for your domain)
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

### 2. Database Setup

#### Option A: Managed Database (Recommended)

Use a managed PostgreSQL service:
- **AWS RDS**: Amazon Relational Database Service
- **Google Cloud SQL**: Managed PostgreSQL
- **Azure Database**: Azure Database for PostgreSQL
- **DigitalOcean**: Managed Databases
- **Railway**: Railway PostgreSQL

#### Option B: Self-Hosted Database

```bash
# Install PostgreSQL
sudo apt update
sudo apt install postgresql postgresql-contrib

# Create database and user
sudo -u postgres psql
CREATE DATABASE lms_prod;
CREATE USER lms_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE lms_prod TO lms_user;
\q
```

### 3. Redis Setup

#### Option A: Managed Redis (Recommended)

Use a managed Redis service:
- **AWS ElastiCache**: Managed Redis
- **Google Cloud Memorystore**: Managed Redis
- **Azure Cache**: Azure Cache for Redis
- **Redis Cloud**: Managed Redis service

#### Option B: Self-Hosted Redis

```bash
# Install Redis
sudo apt install redis-server

# Configure Redis
sudo nano /etc/redis/redis.conf
# Set: requirepass your_redis_password
# Set: bind 127.0.0.1

# Start Redis
sudo systemctl start redis-server
sudo systemctl enable redis-server
```

### 4. Elasticsearch Setup

#### Option A: Managed Elasticsearch (Recommended)

Use a managed Elasticsearch service:
- **AWS OpenSearch**: Managed Elasticsearch
- **Google Cloud Elasticsearch**: Managed service
- **Elastic Cloud**: Official managed service

#### Option B: Self-Hosted Elasticsearch

```bash
# Install Elasticsearch
wget -qO - https://artifacts.elastic.co/GPG-KEY-elasticsearch | sudo apt-key add -
echo "deb https://artifacts.elastic.co/packages/8.x/apt stable main" | sudo tee /etc/apt/sources.list.d/elastic-8.x.list
sudo apt update && sudo apt install elasticsearch

# Configure Elasticsearch
sudo nano /etc/elasticsearch/elasticsearch.yml
# Set: network.host: 0.0.0.0
# Set: discovery.type: single-node

# Start Elasticsearch
sudo systemctl start elasticsearch
sudo systemctl enable elasticsearch
```

### 5. Frontend Deployment (Vercel)

#### Option A: Vercel (Recommended)

1. **Connect Repository**:
   - Go to [Vercel Dashboard](https://vercel.com/dashboard)
   - Click "New Project"
   - Import your Git repository

2. **Configure Build Settings**:
   ```bash
   Framework Preset: Next.js
   Root Directory: frontend
   Build Command: npm run build
   Output Directory: .next
   ```

3. **Environment Variables**:
   ```bash
   NEXT_PUBLIC_API_URL=https://your-api-domain.com
   NEXT_PUBLIC_WS_URL=wss://your-api-domain.com
   ```

4. **Deploy**:
   - Vercel will automatically deploy on every push to main branch
   - Custom domains can be configured in project settings

#### Option B: Other Platforms

**Netlify**:
```bash
# Build command
npm run build

# Publish directory
.next

# Environment variables
NEXT_PUBLIC_API_URL=https://your-api-domain.com
```

**AWS Amplify**:
```bash
# Build settings
version: 1
frontend:
  phases:
    preBuild:
      commands:
        - cd frontend
        - npm install
    build:
      commands:
        - npm run build
  artifacts:
    baseDirectory: frontend/.next
    files:
      - '**/*'
```

### 6. Backend Deployment

#### Option A: Railway (Recommended)

1. **Connect Repository**:
   - Go to [Railway](https://railway.app)
   - Connect your GitHub repository
   - Select the backend folder

2. **Configure Environment**:
   ```bash
   PORT=8000
   DATABASE_URL=postgresql://...
   REDIS_URL=redis://...
   # Add all other environment variables
   ```

3. **Deploy**:
   - Railway will automatically deploy on every push
   - Custom domains can be configured

#### Option B: AWS/GCP/Azure

**AWS ECS/Fargate**:
```yaml
# docker-compose.prod.yml
version: '3.8'
services:
  backend:
    image: your-registry/lms-backend:latest
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - REDIS_URL=${REDIS_URL}
    ports:
      - "8000:8000"
```

**Google Cloud Run**:
```bash
# Build and push image
docker build -t gcr.io/your-project/lms-backend .
docker push gcr.io/your-project/lms-backend

# Deploy to Cloud Run
gcloud run deploy lms-backend \
  --image gcr.io/your-project/lms-backend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

#### Option C: Self-Hosted (VPS/Dedicated Server)

1. **Server Setup**:
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

2. **Deploy Application**:
```bash
# Clone repository
git clone <repository-url>
cd lms

# Configure environment
cp env.example .env
nano .env

# Start services
docker-compose -f docker-compose.prod.yml up -d
```

### 7. SSL/HTTPS Setup

#### Option A: Let's Encrypt (Free)

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Get SSL certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

#### Option B: Cloudflare (Recommended)

1. **Add Domain to Cloudflare**:
   - Add your domain to Cloudflare
   - Update nameservers at your domain registrar

2. **Configure SSL**:
   - Go to SSL/TLS settings
   - Set encryption mode to "Full (strict)"
   - Enable "Always Use HTTPS"

#### Option C: Load Balancer SSL

If using a load balancer (AWS ALB, GCP Load Balancer):
- Configure SSL certificate in the load balancer
- Terminate SSL at the load balancer level
- Use HTTP between load balancer and backend

### 8. Monitoring Setup

#### Prometheus + Grafana

1. **Configure Prometheus**:
```yaml
# monitoring/prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'lms-backend'
    static_configs:
      - targets: ['backend:8000']
    metrics_path: '/metrics'
```

2. **Configure Grafana**:
   - Access Grafana at http://your-domain:3001
   - Default credentials: admin/admin
   - Add Prometheus as data source
   - Import dashboard templates

#### Sentry for Error Tracking

1. **Create Sentry Project**:
   - Go to [Sentry.io](https://sentry.io)
   - Create new project
   - Get DSN

2. **Configure Backend**:
```python
# Add to backend/app/main.py
import sentry_sdk
from sentry_sdk.integrations.fastapi import FastApiIntegration

sentry_sdk.init(
    dsn="your-sentry-dsn",
    integrations=[FastApiIntegration()],
    traces_sample_rate=1.0,
)
```

### 9. Backup Strategy

#### Database Backup

```bash
# Automated backup script
#!/bin/bash
BACKUP_DIR="/backups"
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump $DATABASE_URL > $BACKUP_DIR/lms_backup_$DATE.sql

# Keep only last 7 days
find $BACKUP_DIR -name "lms_backup_*.sql" -mtime +7 -delete
```

#### File Storage Backup

If using AWS S3:
```bash
# Enable versioning
aws s3api put-bucket-versioning --bucket your-bucket --versioning-configuration Status=Enabled

# Cross-region replication
aws s3api put-bucket-replication --bucket your-bucket --replication-configuration file://replication.json
```

### 10. Scaling Considerations

#### Horizontal Scaling

1. **Load Balancer**:
   - Use AWS ALB, GCP Load Balancer, or Nginx
   - Configure health checks
   - Enable sticky sessions if needed

2. **Database Scaling**:
   - Read replicas for read-heavy workloads
   - Connection pooling (PgBouncer)
   - Database sharding for very large datasets

3. **Caching**:
   - Redis Cluster for high availability
   - CDN for static assets
   - Application-level caching

#### Vertical Scaling

1. **Resource Monitoring**:
   - Monitor CPU, memory, disk usage
   - Set up alerts for resource thresholds
   - Plan for peak usage periods

2. **Performance Optimization**:
   - Database query optimization
   - Frontend bundle optimization
   - Image optimization and compression

### 11. Security Checklist

- [ ] Change all default passwords
- [ ] Enable HTTPS/SSL
- [ ] Configure firewall rules
- [ ] Set up rate limiting
- [ ] Enable security headers
- [ ] Configure CORS properly
- [ ] Set up monitoring and alerting
- [ ] Regular security updates
- [ ] Backup and disaster recovery plan
- [ ] Access control and permissions

### 12. Maintenance

#### Regular Tasks

1. **Updates**:
   - Keep dependencies updated
   - Apply security patches
   - Monitor for vulnerabilities

2. **Monitoring**:
   - Check application logs
   - Monitor performance metrics
   - Review error rates

3. **Backups**:
   - Verify backup integrity
   - Test restore procedures
   - Document recovery processes

This deployment guide provides comprehensive instructions for deploying the AI-Powered LMS in various environments, from development to production scale.






