# Observability

## What it is
Observability means being able to understand what the system did and why.

## Why it matters
AI systems fail in more places than a normal CRUD application:
- fetch may fail
- parsing may fail
- embeddings may fail
- retrieval may be weak
- model calls may be slow or expensive

## What to capture in this project
- request IDs and job IDs
- source type and source reference
- import and ingestion status changes
- retrieval latency and top-k counts
- token usage and answer latency
- error reasons

## Good v1 goal
Make debugging straightforward enough that you can answer:
- what happened
- where it failed
- what source it came from
- what the model saw

