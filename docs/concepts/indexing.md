# Indexing

## What it is
Indexing means storing data in a form that can be searched efficiently later.

## Why it matters here
If chunks are stored without a good search path, query-time retrieval becomes too slow or too limited.

## In this project
The main index is:
- PostgreSQL for metadata and relational data
- `pgvector` for vector similarity search over chunk embeddings

## What gets indexed
- chunk embeddings
- chunk metadata
- document ownership and permissions context
- source or provenance metadata when useful

## Good v1 goal
Keep the index simple, explainable, and tied closely to the chunk table.

