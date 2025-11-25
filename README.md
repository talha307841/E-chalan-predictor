E-Chalan Predictive Safety System
=================================

Build a production-grade cross-platform driver safety experience that predicts entry into challan (ticket) zones and proactively alerts users. This document captures the architecture plan, delivery strategy, and immediate setup tasks for Cursor to execute.

Table of Contents
-----------------

1. [Repos & High-Level Architecture](#repos--high-level-architecture)  
2. [Branching & CI Strategy](#branching--ci-strategy)  
3. [Project Roles & Team Size](#project-roles--team-size)  
4. [Deliverables & Milestones](#deliverables--milestones)  
5. [Sprint Plan (12 Sprints)](#sprint-plan-12-sprints)  
6. [Issue Templates](#issue-templates)  
7. [API Contracts & DB Schema](#api-contracts--db-schema)  
8. [ML Pipeline Plan](#ml-pipeline-plan)  
9. [Mobile Implementation Notes](#mobile-implementation-notes)  
10. [Testing Plan](#testing-plan)  
11. [Deployment & Rollout Plan](#deployment--rollout-plan)  
12. [Observability & Incident Response](#observability--incident-response)  
13. [Security & Privacy Checklist](#security--privacy-checklist)  
14. [Acceptance Criteria / Definition of Done](#acceptance-criteria--definition-of-done)  
15. [Effort & Cost Estimates](#effort--cost-estimates)  
16. [Next Steps & Requested Artifacts](#next-steps--requested-artifacts)

Repos & High-Level Architecture
-------------------------------

- Separate repositories (or monorepo packages) for clear ownership:  
  - `e-chalan/backend`: FastAPI (or Django) API, PostGIS migrations, Celery, API tests.  
  - `e-chalan/ml`: data ingestion, feature engineering, notebooks, model exports, registry hooks.  
  - `e-chalan/android`: Kotlin + Jetpack Compose, TFLite runtime, Room caching.  
  - `e-chalan/ios`: Swift + SwiftUI, CoreML runtime, CoreData caching.  
  - `e-chalan/infra`: Terraform/Pulumi, Dockerfiles, K8s manifests/Helm charts, GitHub Actions runners.  
  - `e-chalan/docs`: architecture notes, onboarding, privacy policy, store metadata.  
  - `e-chalan/ops`: runbooks, pager rotations, Grafana dashboards, backup procedures.
- Every repo ships with `README.md`, `CONTRIBUTING.md`, `CODE_STYLE.md`, issue/PR templates, and GitHub Actions workflows kept in sync via reusable workflow fragments.

Branching & CI Strategy
-----------------------

- Protected hierarchy: `main` (production) ← `staging` ← feature branches (`feat/*`, `fix/*`, `chore/*`).  
- Requirements: PR review + status checks before merging to `staging` or `main`; signed tags for releases.
- CI stages:  
  - **PR checks**: lint, unit tests, type checks, security scans.  
  - **Staging build**: integration tests, backend container build, Android debug APK, iOS test IPA, ML export smoke.  
  - **Main deploy**: terraform plan+apply (manual approval), push backend Docker image, publish model manifest.
- Release artifacts: backend Docker tag `vX.Y.Z`, TFLite/CoreML binaries (S3), Android AAB/APK for Play Beta, iOS TestFlight IPA.

Project Roles & Team Size
-------------------------

- Product Manager/Owner (1), Tech Lead/Backend (1), Android Engineer (1), iOS Engineer (1), ML Engineer (1), DevOps/SRE (1), QA Engineer (1), fractional UX Designer (0.5) and Security/Privacy advisor (consulting).  
- Scale by duplicating backend/mobile roles as needed; total 6–8 FTE for v1.

Deliverables & Milestones
-------------------------

1. **Milestone 0 – Setup**: repos, infra bootstrap, onboarding docs.  
2. **Milestone 1 – MVP**: map + camera layers, background location, rule-based alerts, backend telemetry, admin dashboard.  
3. **Milestone 2 – Predictive ML**: training pipeline, on-device model integration, risk score UX, model versioning.  
4. **Milestone 3 – Hardening**: offline support, map caching, battery optimization, store submission artifacts.  
5. **Milestone 4 – Launch**: beta/pilot, monitoring/hotfix, public release + marketing.

Sprint Plan (12 Sprints)
------------------------

Each sprint is 2 weeks (Sprint 0 is 1-week prep). Issues reference acceptance criteria, tasks, dependencies, and estimates.

| Sprint | Focus | Representative Issues |
| ------ | ----- | --------------------- |
| 0 | Setup | Create repos, templates, CI skeleton, local PostGIS container, dev env instructions. |
| 1 | Backend & DB MVP | Schema + migrations, `GET /cameras?bbox`, GeoJSON seed loader. |
| 2 | Mobile Basic | Map view, camera overlay, background location permissions, Room/CoreData caching. |
| 3 | Rule Alerts | Geofence logic, notification engine, configurable thresholds. |
| 4 | Telemetry & Admin | `/telemetry` ingestion, admin dashboard MVP, opt-in handling. |
| 5 | Camera Ingestion | OSM/government/crowd pipelines, report verification flow. |
| 6 | ML Dataset | Telemetry preprocessing, label generation, feature scripts. |
| 7 | Model Training | LightGBM baseline, evaluation suite, TFLite/CoreML exports. |
| 8 | On-Device Integration | Integrate models, risk smoothing UX, version gating. |
| 9 | Offline & Battery | Tile caching, adaptive GPS, activity recognition gating. |
| 10 | QA & Compliance | Automated tests, accessibility, privacy policy, store artifacts. |
| 11 | Beta Rollout | TestFlight/Play Beta, telemetry review, P0/P1 triage. |
| 12 | Launch & Post | Production hardening, backups, monitoring dashboards, marketing assets. |

Issue Templates
---------------

- **Feature**: title `feat: [area] summary`; body includes Purpose, Acceptance Criteria (Given/When/Then), Tasks, Dependencies, Estimate; labels `feature`, area (`mobile/android`, `backend`, etc.), sprint tag (`sprint-X`).  
- **Bug**: title `bug: [component] summary`; fields for Steps to Reproduce, Expected, Actual, Logs, Device/Environment, Priority.  
- **PR Template**: Summary, Approach, Testing instructions, Screenshots/video, Checklist (lint ✔, tests ✔, docs ✔, security ✔, migrations ✔, model eval ✔ when relevant).

API Contracts & DB Schema
-------------------------

**Database (PostGIS):**

```
CREATE TABLE cameras (
  id UUID PRIMARY KEY,
  name TEXT,
  type TEXT,
  geom GEOGRAPHY(POINT, 4326),
  radius_m INT,
  speed_limit_kmph INT,
  enforcement_hours TEXT,
  source TEXT,
  confidence FLOAT,
  last_verified TIMESTAMP
);
CREATE INDEX idx_cameras_geom ON cameras USING GIST(geom);

CREATE TABLE telemetry_points (
  id BIGSERIAL PRIMARY KEY,
  device_hash TEXT,
  trip_id UUID,
  ts TIMESTAMP,
  lat DOUBLE PRECISION,
  lng DOUBLE PRECISION,
  speed_kmph FLOAT,
  heading FLOAT,
  accel FLOAT,
  extra JSONB
);
CREATE INDEX idx_telemetry_trip ON telemetry_points(trip_id);
```

**APIs:** (JSON, authenticated unless noted)

- `GET /cameras?bbox=lat1,lng1,lat2,lng2` → GeoJSON FeatureCollection of cameras intersecting bbox.  
- `POST /telemetry` → `{ device_hash, trip_id, points: [{ ts, lat, lng, speed, heading, accel }] }`.  
- `GET /model/latest` → `{ version, hash, download_url, min_app_version, notes }`.  
- `POST /report_camera` → `{ lat, lng, type, speed_limit_kmph?, photo_url?, notes }`.  
- Full OpenAPI spec to live in backend repo (`app/openapi.yaml`) and gate CI validations.

ML Pipeline Plan
----------------

- **Data flow**: raw telemetry → preprocessing (map-match, smoothing, quality filters) → label generator (enter-in-T window) → feature engineering (distance_to_camera, speed_over_limit, heading alignment, accel stats).  
- **Splits**: temporal + geographic to avoid leakage; maintain evaluation sets per city.  
- **Baseline model**: LightGBM; track metrics via MLflow/W&B (precision@k, recall@k, FPR, calibration).  
- **Deployment**: best model exported to TFLite (post-training quantization) and CoreML; stored at `s3://e-chalan-models/v{n}/` with manifest JSON referencing file hashes and minimum supported app versions.  
- **Infra**: Dockerized notebooks, GPU-enabled runner option, datasets in S3/MinIO; CI smoke job verifies conversion and manifest integrity.

Mobile Implementation Notes
---------------------------

- **Location sampling**: use FusedLocationProvider (Android) / CoreLocation (iOS). Sample at ~1 Hz when driving (activity recognition + speed > 10 km/h) and throttle to 0.1 Hz when idle; pause in low-power or airplane modes.  
- **Geospatial caching**: maintain nearest 10 cameras per tile in Room/CoreData; distance calculations via haversine/geodesic functions; refresh cache when user moves >500 m or tile expiration hits.  
- **Notifications**: progressive alerts at ~800 m, 500 m, 200 m with vibration/audio cues; enforce 5-minute cooldown per camera; allow user-configurable sensitivity.  
- **Offline & battery**: download tiles for commute areas, adapt GPS polling frequency, toggle background tracking using activity recognition; ensure App Store-compliant always-on location copy and privacy disclosures.

Testing Plan
------------

- **Automated**: backend pytest + PostGIS integration, contract tests vs OpenAPI; mobile unit tests (Kotlin/JUnit, Swift/XCTest), UI tests for location + notification flows; ML pipeline unit/property tests for data integrity and evaluation scripts.  
- **Manual/Field**: driving runs in pilot cities (Karachi, Lahore), overnight battery burn, GPS edge cases (tunnels, stacked roads).  
- **Coverage goals**: ≥80% for new modules, enforced in CI; telemetry opt-in/exclusion rules manually verified each release.

Deployment & Rollout Plan
-------------------------

- Environments: local docker-compose → staging cluster (protected) → production cluster.  
- Infra: Kubernetes (EKS/GKE/DO), managed Postgres with PostGIS, object storage (S3/R2).  
- CI/CD: merge to `staging` triggers integration deploy; merge to `main` performs gated terraform apply and blue/green or rolling rollout.  
- Mobile releases: internal testing → closed beta (TestFlight/Play Beta) → gradual rollout (10%→50%→100%) with telemetry monitoring and crash regression gates.

Observability & Incident Response
---------------------------------

- **Monitoring**: Prometheus + Grafana dashboards for backend/worker metrics; synthetic health checks; Firebase Analytics / Amplitude (PII-free).  
- **Logging**: central ELK or CloudWatch, structured JSON logs with correlation IDs.  
- **Error tracking**: Sentry for backend/mobile; Ops repo stores runbooks, alert routing, severity matrix.  
- **Incidents**: on-call rotation, triage owner, rollback strategy (previous Docker image/model), comms templates for stakeholders and pilot testers.

Security & Privacy Checklist
----------------------------

- Enforce TLS everywhere, strict input validation, rate limiting, and WAF rules.  
- Hash + salt device identifiers with rotation; encrypt PII at rest and in transit.  
- Explicit opt-in/opt-out for telemetry; default retention 90 days (configurable).  
- Regular dependency scanning (SCA), container image scanning, signed/encrypted model binaries.  
- Legal/privacy review to ensure solution does not promote enforcement evasion; publish privacy policy and data-use statement.

Acceptance Criteria & Definition of Done
----------------------------------------

- Feature DoD: implementation, unit tests (≥80% coverage), integration tests passed in CI, documentation (README/API/migrations) updated, security scan clean, UX review artifacts (screens/video), performance/battery benchmarks recorded.  
- Model DoD: training/eval notebook, metric report, exported artifacts (TFLite/CoreML) with manifest, backward compatibility verification.

Effort & Cost Estimates
-----------------------

- Timeline: 8–12 weeks for core MVP (backend + rule-based mobile + telemetry), 6–8 weeks for ML integration, 6–8 weeks for hardening/launch → total 20–28 weeks with 6–8 FTE.  
- Baseline monthly infra costs: managed Postgres/storage $100–400, app hosting/K8s/object storage $200–600, monitoring/analytics $50–300, map APIs $100–1000 depending on usage.

Next Steps & Requested Artifacts
--------------------------------

1. Create repositories with shared templates, branch protection rules, and seed CI workflows.  
2. Bootstrap CI (lint + unit tests) for each repo.  
3. File Sprint 0 issues: developer environment, PostGIS dev container, infra skeleton.  
4. File Sprint 1 issues: DB schema, `GET /cameras` API, GeoJSON seed loader.  
5. Assign roles, prep pilot tester roster (~50), assemble initial camera GeoJSON seed.

Please provide the following so Cursor can proceed immediately:

1. Sprint 0–3 Cursor-ready issue list JSON.  
2. Complete OpenAPI spec covering `/cameras`, `/telemetry`, `/model/latest`, `/report_camera`.  
3. (Optional but helpful) PostGIS migration SQL + sample GeoJSON seed, Android/iOS location service skeletons, ML training notebook skeleton.