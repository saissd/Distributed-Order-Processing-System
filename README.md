# Distributed Order Processing System

DoorDash-style backend simulation using **FastAPI + PostgreSQL + Docker Compose**. 
Implements a three-sided marketplace: **customers, merchants, dashers** with orders and assignments.

## Quickstart

```bash
# 1) Start services
docker compose up --build -d

# 2) Apply migrations & seed demo data
docker compose exec api bash -lc "alembic upgrade head && python seed.py"

# 3) Open docs
# http://localhost:8000/docs
```
