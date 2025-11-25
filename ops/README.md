# E-Chalan Operations

Runbooks, monitoring configurations, and incident response procedures.

## Structure

```
ops/
├── runbooks/               # Operational runbooks
│   ├── incident-response.md
│   ├── database-backup.md
│   └── model-deployment.md
├── monitoring/             # Monitoring configs
│   ├── prometheus/
│   ├── grafana/
│   └── alerts/
└── backups/                # Backup procedures
```

## Runbooks

### Incident Response

1. **Triage**: Assess severity (P0-P3)
2. **Communicate**: Notify team via Slack/PagerDuty
3. **Investigate**: Check logs, metrics, dashboards
4. **Resolve**: Apply fix or rollback
5. **Post-mortem**: Document and learn

### Database Backup

- Automated daily backups to S3
- Retention: 30 days
- Restore procedure documented in runbooks

### Model Deployment

1. Train and evaluate model
2. Export to TFLite/CoreML
3. Upload to S3 with manifest
4. Update `/model/latest` endpoint
5. Monitor adoption and accuracy

## Monitoring

- **Prometheus**: Metrics collection
- **Grafana**: Dashboards and visualization
- **Sentry**: Error tracking
- **CloudWatch**: AWS service metrics

## On-Call

- Rotation schedule in PagerDuty
- Escalation policies defined
- Runbooks accessible 24/7

