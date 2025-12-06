# E-Chalan Production Deployment Guide

## 🚀 Quick Start (Production)

### Prerequisites
- Docker & Docker Compose installed
- Domain name configured (optional but recommended)
- SSL certificate (Let's Encrypt recommended)

### 1. Clone and Configure

```bash
# Clone the repository
git clone <your-repo-url>
cd E-chalan-predictor

# Copy and configure environment variables
cp .env.example .env

# Edit .env with your production values
nano .env
```

**Critical: Change these values in `.env`:**
```bash
POSTGRES_PASSWORD=<strong-password>
SECRET_KEY=<random-jwt-secret>
CORS_ORIGINS=https://yourdomain.com
VITE_API_URL=https://api.yourdomain.com
```

### 2. Start All Services

```bash
# Start the full stack
docker-compose up -d

# Check service status
docker-compose ps

# View logs
docker-compose logs -f
```

### 3. Initialize Database

```bash
# Run migrations
docker-compose exec backend python -c "from app.database import init_db; init_db()"

# Create ML model
docker-compose exec backend python app/ml_model.py

# (Optional) Seed test data
docker-compose exec backend python init_db.py
```

### 4. Access Your Application

- **Frontend**: http://localhost:3000 (or your domain)
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## 🔒 Production Security Checklist

### Essential Security Steps

- [ ] Change `SECRET_KEY` in `.env`
- [ ] Use strong `POSTGRES_PASSWORD`
- [ ] Enable HTTPS (SSL/TLS certificates)
- [ ] Update `CORS_ORIGINS` to specific domains
- [ ] Set `DEBUG=false`
- [ ] Enable firewall (only ports 80, 443 open)
- [ ] Use environment variables (never commit `.env`)
- [ ] Enable rate limiting (already configured)
- [ ] Set up database backups
- [ ] Configure monitoring/logging

### SSL/HTTPS Setup

#### Option A: Let's Encrypt (Recommended)

```bash
# Install certbot
sudo apt install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Certificates will auto-renew
```

#### Option B: Custom Certificate

Place your SSL certificates in `nginx/ssl/`:
```
nginx/ssl/cert.pem
nginx/ssl/key.pem
```

---

## 📊 Monitoring & Maintenance

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db
```

### Database Backup

```bash
# Create backup
docker-compose exec db pg_dump -U echalan echalan > backup_$(date +%Y%m%d).sql

# Restore backup
docker-compose exec -T db psql -U echalan echalan < backup_20231205.sql
```

### Health Checks

```bash
# Backend health
curl http://localhost:8000/health

# Database connection
docker-compose exec backend python -c "from app.database import engine; print(engine.connect())"

# Frontend health
curl http://localhost:3000/health
```

### Update Application

```bash
# Pull latest code
git pull origin main

# Rebuild and restart
docker-compose down
docker-compose up -d --build

# Run migrations if needed
docker-compose exec backend alembic upgrade head
```

---

## 🌐 Cloud Deployment Options

### AWS Deployment

#### Using EC2

1. **Launch EC2 instance** (Ubuntu 22.04, t3.medium or larger)
2. **Install Docker & Docker Compose**
3. **Clone repository and configure .env**
4. **Set up RDS (PostgreSQL)** for database
5. **Configure security groups** (ports 80, 443)
6. **Use Application Load Balancer** for scaling
7. **Set up CloudWatch** for monitoring

```bash
# On EC2 instance
sudo apt update && sudo apt install -y docker.io docker-compose
sudo usermod -aG docker $USER

# Clone and run
git clone <repo-url>
cd E-chalan-predictor
cp .env.example .env
# Edit .env with RDS endpoint
docker-compose up -d
```

#### Using ECS (Fargate)

1. Build and push images to ECR
2. Create ECS cluster
3. Define task definitions
4. Set up load balancer
5. Configure auto-scaling

### Google Cloud Platform

#### Using Cloud Run

```bash
# Build and push to GCR
gcloud builds submit --tag gcr.io/PROJECT_ID/echalan-backend backend/
gcloud builds submit --tag gcr.io/PROJECT_ID/echalan-frontend frontend/

# Deploy
gcloud run deploy echalan-backend \
  --image gcr.io/PROJECT_ID/echalan-backend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated

gcloud run deploy echalan-frontend \
  --image gcr.io/PROJECT_ID/echalan-frontend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### DigitalOcean App Platform

1. Connect GitHub repository
2. Configure build settings (auto-detected from Dockerfile)
3. Set environment variables
4. Add database (PostgreSQL managed database)
5. Deploy

---

## 🧪 CI/CD Pipeline

### GitHub Actions (Already Configured)

The project includes CI/CD workflows in `.github/workflows/`:

- **backend-ci.yml**: Tests, linting, security scanning
- **frontend-ci.yml**: Build, test, deploy

### Triggering Builds

```bash
# Push to main
git push origin main  # Triggers full CI/CD

# Pull request
git push origin feature-branch  # Triggers tests only
```

### Adding Deployment Secrets

In GitHub repository settings → Secrets:
- `DOCKER_USERNAME`
- `DOCKER_PASSWORD`
- `AWS_ACCESS_KEY_ID` (if using AWS)
- `AWS_SECRET_ACCESS_KEY`

---

## 📈 Scaling

### Horizontal Scaling

**Backend:**
```yaml
# docker-compose.yml
backend:
  deploy:
    replicas: 3  # Run 3 instances
```

**Use Nginx load balancer:**
```nginx
upstream backend {
    server backend:8000;
    server backend-2:8000;
    server backend-3:8000;
}
```

### Database Scaling

- Use PostgreSQL replica for read queries
- Enable connection pooling (pgBouncer)
- Set up Redis for caching

### WebSocket Scaling

For multiple backend instances with WebSocket:
- Use Redis Pub/Sub for message broadcasting
- Configure sticky sessions in load balancer

---

## 🐛 Troubleshooting

### Common Issues

**1. Database Connection Failed**
```bash
# Check if database is running
docker-compose ps db

# Check logs
docker-compose logs db

# Test connection
docker-compose exec backend python -c "from app.database import engine; engine.connect()"
```

**2. Port Already in Use**
```bash
# Change ports in docker-compose.yml or .env
BACKEND_PORT=8001
FRONTEND_PORT=3001
```

**3. Slow Performance**
```bash
# Check resource usage
docker stats

# Increase resources in docker-compose.yml
deploy:
  resources:
    limits:
      cpus: '2'
      memory: 2G
```

**4. WebSocket Not Connecting**
```bash
# Check CORS settings
# Ensure WebSocket proxy is configured in nginx
```

---

## 📝 Environment Variables Reference

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `POSTGRES_USER` | Database username | echalan | Yes |
| `POSTGRES_PASSWORD` | Database password | - | Yes |
| `POSTGRES_DB` | Database name | echalan | Yes |
| `SECRET_KEY` | JWT signing key | - | Yes |
| `DEBUG` | Debug mode | false | No |
| `CORS_ORIGINS` | Allowed origins | * | Yes (prod) |
| `REDIS_URL` | Redis connection | redis://redis:6379/0 | No |
| `VITE_API_URL` | Frontend API URL | http://localhost:8000 | Yes (prod) |

---

## 🎯 Performance Optimization

### Backend

1. **Enable Redis caching**
2. **Use database indexes**
3. **Implement query optimization**
4. **Enable GZIP compression**
5. **Use CDN for static files**

### Frontend

1. **Enable lazy loading**
2. **Optimize images (WebP)**
3. **Code splitting**
4. **Service worker for caching**
5. **Use CDN for assets**

---

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [PostgreSQL Performance Tuning](https://www.postgresql.org/docs/current/performance-tips.html)
- [React Best Practices](https://react.dev/learn)
- [Let's Encrypt](https://letsencrypt.org/)

---

## 🆘 Support

For issues and questions:
1. Check the logs: `docker-compose logs -f`
2. Review API docs: http://localhost:8000/docs
3. Check GitHub Issues
4. Consult the walkthrough: `/brain/walkthrough.md`

---

**Last Updated**: December 2024  
**Version**: 1.0.0
