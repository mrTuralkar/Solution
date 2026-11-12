
# Solution — Architecture

## Architecture Style

Two-service, domain-based microservices architecture.

## Frontend

React + TypeScript

## Service 1: Django Core

Responsibilities:
- Identity and authentication
- Organizations and departments
- Memberships, roles and permissions
- Business records and IT support tickets
- Core audit logs

Database:
- core_db
- Django ORM
- Django migrations

## Service 2: FastAPI AI Platform

Responsibilities:
- Document management and ingestion
- Embeddings and vector retrieval
- RAG and source citations
- AI agents and tool execution
- AI execution records

Database:
- ai_db
- SQLAlchemy 2.x
- Alembic
- pgvector

## Communication

- Synchronous REST APIs for immediate operations
- RabbitMQ and Celery for background processing
- No direct cross-service database access

## Supporting Infrastructure

- PostgreSQL
- Redis
- RabbitMQ
- AWS S3
- Docker and Docker Compose
- Traefik locally
- AWS ECS Fargate for deployment
- OpenTelemetry and LangSmith