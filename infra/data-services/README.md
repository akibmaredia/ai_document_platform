# Data Services Infrastructure

This directory should describe the shared platform services used by the app.

It should eventually cover:
- Postgres provisioning and extension requirements such as `pgvector`
- Redis usage boundaries for queues and transient runtime state
- object storage structure for raw document assets
- backup and retention expectations
- local-vs-production differences

Expected future assets:
- database provisioning notes
- storage key layout conventions
- backup and restore guidance

This directory should focus on system dependencies, not application ORM models.
