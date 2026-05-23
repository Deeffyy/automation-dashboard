# ⚙️ Automation Dashboard

> Internal automation and reporting platform for workflow management and integrations

A clean engineering system for managing background jobs, scheduled tasks, API integrations, and automated reporting — built for internal tooling teams.

---

## ✨ Features

- **Task Scheduler** — cron-style and interval-based job scheduling via APScheduler
- **Background Workers** — async Celery workers for long-running tasks
- **API Integrations** — pluggable connector system for third-party APIs
- **Report Generation** — automated PDF/CSV report generation and delivery
- **Job Logs & History** — persistent execution logs with success/failure tracking
- **Webhook Receiver** — ingest events from external services
- **REST API** — full control over jobs and integrations via API
- **Dockerized** — all services run via Docker Compose

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────────┐
│                   FastAPI REST API                    │
│           /jobs  /reports  /integrations  /logs       │
└──────────┬──────────────────────┬────────────────────┘
           │                      │
    ┌──────▼──────┐        ┌──────▼──────┐
    │  APScheduler│        │    Celery    │
    │  (cron jobs)│        │   Workers   │
    └──────┬──────┘        └──────┬──────┘
           │                      │
    ┌──────▼──────────────────────▼──────┐
    │           PostgreSQL               │
    │   jobs | logs | integrations       │
    └────────────────────────────────────┘
```

### Project Structure

```
automation-dashboard/
│
├── app/                        # FastAPI application
│   ├── api/v1/endpoints/       # jobs, reports, integrations, logs
│   ├── core/                   # config, logging, scheduler setup
│   ├── models/                 # Job, Log, Integration ORM models
│   ├── schemas/                # Pydantic schemas
│   ├── services/               # business logic
│   ├── tasks/                  # Celery task definitions
│   └── reports/                # report generators
│
├── worker/                     # Celery worker entrypoint
├── docker/                     # Dockerfiles
├── docker-compose.yml
├── .env.example
└── requirements.txt
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Web Framework | FastAPI 0.110 |
| Task Queue | Celery 5.x + Redis |
| Scheduler | APScheduler 3.x |
| Database | PostgreSQL 15 |
| ORM | SQLAlchemy 2.0 (async) |
| Containerization | Docker + Docker Compose |
| Reports | ReportLab / csv |

---

## 🚀 Quick Start

```bash
git clone https://github.com/yourname/automation-dashboard.git
cd automation-dashboard
cp .env.example .env
docker-compose up -d
docker-compose exec api alembic upgrade head
```

API docs: `http://localhost:8000/docs`

---

## ⚙️ Environment Variables

See [`.env.example`](.env.example) for all options.

```
DATABASE_URL       — PostgreSQL connection
REDIS_URL          — Redis for Celery broker
SECRET_KEY         — API security key
REPORT_OUTPUT_DIR  — Where to save generated reports
```

---

## 📡 API Reference

### Jobs

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/jobs` | List all scheduled jobs |
| `POST` | `/api/v1/jobs` | Create new job |
| `PATCH` | `/api/v1/jobs/{id}` | Enable/disable/edit job |
| `DELETE` | `/api/v1/jobs/{id}` | Remove job |
| `POST` | `/api/v1/jobs/{id}/run` | Trigger job manually |

### Logs

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/logs` | Execution history |
| `GET` | `/api/v1/logs/{job_id}` | Logs for specific job |

### Reports

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/v1/reports/generate` | Generate report on demand |
| `GET` | `/api/v1/reports` | List generated reports |

### Integrations

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/integrations` | List configured integrations |
| `POST` | `/api/v1/integrations` | Add new integration |
| `POST` | `/api/v1/webhook/{slug}` | Receive webhook event |

---

## 🔧 Built-in Job Types

| Type | Description |
|---|---|
| `http_request` | Periodic HTTP GET/POST to any URL |
| `report_generate` | Scheduled CSV/PDF report generation |
| `db_cleanup` | Archive or purge old records |
| `notification` | Scheduled Slack/email/Telegram alerts |
| `data_sync` | Pull data from external APIs |

---

## 📄 License

MIT
