# Python Data Quality Audit API

Production-style Python backend for validating CSV datasets before they enter reporting, operations, or automation workflows.

Built to demonstrate practical Python development: FastAPI, pandas, SQLAlchemy, clean architecture, Docker, CI, testing, structured logs, and API-first design.

## Recruiter Scan

- Python 3.12 + FastAPI backend with layered service/repository architecture
- CSV upload API powered by pandas profiling and validation logic
- SQLAlchemy persistence for historical audit runs
- Quality scoring, duplicate detection, missing-value analysis, and remediation recommendations
- Health endpoint, request timing middleware, structured JSON logging, Docker, Makefile, and GitHub Actions CI
- Pytest coverage for API routes and core data-quality logic

## Business Problem

Operations teams often receive CSV exports from vendors, CRMs, ERPs, and internal systems. Bad files cause broken dashboards, wrong reports, failed automations, and manual rework. This service audits incoming datasets before downstream processing.

## Architecture

```mermaid
flowchart LR
    Client["Client / Analyst"] --> API["FastAPI Upload API"]
    API --> Service["Audit Service"]
    Service --> Profiler["Pandas Data Profiler"]
    Service --> Repo["Audit Repository"]
    Repo --> DB[("SQLite / SQL Database")]
    API --> Logs["Structured JSON Logs"]
```

## API Examples

### Upload CSV for Audit

```bash
curl -X POST "http://localhost:8000/api/v1/audits/csv" \
  -F "file=@docs/sample_orders.csv"
```

### Example Response

```json
{
  "filename": "sample_orders.csv",
  "row_count": 4,
  "column_count": 5,
  "duplicate_rows": 1,
  "missing_cells": 2,
  "quality_score": 88.5,
  "status": "pass",
  "report": {
    "recommendations": [
      "Review duplicate rows before downstream processing."
    ]
  }
}
```

## Endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/api/v1/health` | Service health check |
| POST | `/api/v1/audits/csv` | Upload and audit a CSV |
| GET | `/api/v1/audits` | List historical audit runs |
| GET | `/api/v1/audits/{audit_id}` | Retrieve one audit report |
| GET | `/docs` | Swagger UI |

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
make dev
```

Open Swagger:

```text
http://localhost:8000/docs
```

Run tests:

```bash
make test
```

## Docker

```bash
docker compose up --build
```

Verify startup:

```bash
curl http://localhost:8000/api/v1/health
```

## Why This Project Matters

This project is intentionally scoped like a real internal Python service: small enough to understand quickly, but built with the engineering habits expected in production systems.

It demonstrates:

- API design and request validation
- Python data processing with pandas
- SQLAlchemy modeling and persistence
- service/repository separation
- structured logging and request timing
- Dockerized startup
- automated tests and CI

## Future Enhancements

- PostgreSQL deployment profile
- async background audits for large files
- role-based authentication
- S3/GCS upload integration
- Great Expectations validation suites
- Prometheus metrics and dashboarding
- webhook callbacks for downstream workflow automation
