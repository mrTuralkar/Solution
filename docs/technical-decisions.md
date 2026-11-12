
# Solution — Technical Decisions

## ADR-001: Two Backend Services

Decision:
Use Django Core and FastAPI AI Platform.

Reason:
Separate business-domain ownership from AI-specific
processing and workflows.

Trade-off:
Independent deployment and ownership introduce
network, operational and integration complexity.

## ADR-002: Separate Databases

Decision:
Use core_db and ai_db within one initial
PostgreSQL cluster.

Reason:
Each service independently owns its data schema.

Trade-off:
Cross-service consistency requires API or
event-based coordination.

## ADR-003: Background Processing

Decision:
Use Celery with RabbitMQ.

Reason:
Document extraction, chunking and embedding
generation should not block HTTP requests.

Trade-off:
Workers require retry, idempotency and
failure-handling mechanisms.

## ADR-004: Identity Authority

Decision:
Django Core is the initial identity authority.

Reason:
Maintain one source of truth for user identity,
organization membership and business permissions.

Trade-off:
FastAPI requires secure token verification and
trusted authorization integration.