# E-Chalan Infrastructure

Infrastructure as Code for deploying E-Chalan services.

## Structure

```
infra/
├── terraform/              # Terraform configurations
│   ├── environments/
│   │   ├── staging/
│   │   └── production/
│   └── modules/
│       ├── eks/
│       ├── rds/
│       └── s3/
├── kubernetes/             # K8s manifests
│   ├── backend/
│   ├── celery/
│   └── ingress/
├── docker/                 # Dockerfiles
└── helm/                   # Helm charts
```

## Prerequisites

- Terraform 1.5+
- AWS CLI configured
- kubectl configured
- Helm 3.0+

## Deployment

### Staging

```bash
cd terraform/environments/staging
terraform init
terraform plan
terraform apply
```

### Production

```bash
cd terraform/environments/production
terraform init
terraform plan  # Review carefully!
terraform apply
```

## Services

- **Backend API**: FastAPI on EKS
- **Database**: RDS PostgreSQL with PostGIS
- **Redis**: ElastiCache for Celery
- **S3**: Model storage and static assets
- **CloudFront**: CDN for model downloads

## Contributing

See [CONTRIBUTING.md](../docs/CONTRIBUTING.md)

