# AI Document Intelligence Platform - Codex Build Brief

## Goal
Build a production-style **AI document intelligence platform** that ingests documents, indexes them for retrieval, answers questions with **citation-grounded responses**, enforces **role-based access**, and exposes basic **evaluation and observability**.

This project should feel like a real backend/platform system with AI capabilities, not a toy "chat with PDF" demo.

---

## Why this project
This project is intended to showcase **AI engineering** capability while staying grounded in strong software engineering:
- document ingestion pipelines
- source adapter design
- chunking and embeddings
- vector search / retrieval
- citation-grounded answer generation
- background job processing
- auth and RBAC
- observability and structured logging
- evaluation of retrieval/answer quality
- clean deployment and developer experience

---

## Supporting docs
This brief is the product and implementation specification for the system we are building.

AI engineering learning notes live separately under [docs/concepts/README.md](docs/concepts/README.md) so the brief stays focused on scope, architecture, and delivery.

---

## Product requirements

### Product positioning
The first version should be useful as a personal or small-team **AI/engineering documentation assistant**.

Good initial document types:
- architecture docs
- internal runbooks
- API notes
- design docs
- Markdown knowledge bases
- PDFs exported from technical documentation

The product path is:
- build something genuinely useful for your own workflow first
- make the architecture strong enough that it could later expand into a team or enterprise product

### Core user flows
1. A user can sign in.
2. A user can submit a document through either:
   - manual upload
   - one-time remote import from a presigned URL or remote file URL
3. The system validates the source and creates a document + source record.
4. The system stores or fetches the raw file into canonical storage.
5. The system asynchronously ingests the document.
6. The system extracts text, chunks it, generates embeddings, and stores chunk metadata.
7. An authorized user can ask questions over their accessible documents.
8. The system retrieves relevant chunks and returns an answer with **citations**.
9. The user can view source snippets and provenance used in the answer.
10. Admin/developer-facing logs or dashboards show import status, ingestion status, query latency, and failures.

### Product principles
- one canonical pipeline after intake
- separate source intake concerns from core AI processing
- make failures visible at the correct layer
- keep provider integrations behind thin adapters
- prefer simple, explainable engineering over novelty

### Non-goals for v1
- no complicated multi-agent framework
- no over-engineered workflow engine
- no premature microservices split
- no advanced OCR pipeline unless needed later
- no enterprise SSO initially unless easy to add
- no scheduled sync or provider-native connectors in the first version
- no Google Drive OAuth or similar connector-specific auth in v1

---

## Recommended stack

### Backend
- **Python 3.12+**
- **FastAPI**
- **SQLAlchemy**
- **Pydantic**

### Data and storage
- **PostgreSQL** as primary database
- **pgvector** for embeddings/vector search
- **S3-compatible object storage** for raw document files
- local file storage or **MinIO** in development

### Background jobs
- **Redis + RQ** or **Dramatiq**
- import and ingestion should run asynchronously outside the request lifecycle

### AI layer
- OpenAI-compatible embeddings API
- OpenAI-compatible chat/completions API
- keep provider integration behind a thin adapter interface

### Frontend
- **Next.js** frontend hosted on **Vercel**
- must support:
  - login
  - manual upload
  - remote import
  - list documents
  - ask question
  - show citations and snippets

### Deployment shape
- Vercel for the frontend and user-facing web experience
- separate Python API/worker deployment for background jobs and longer-running AI workflows
- managed Postgres
- managed Redis
- managed object storage

Why this split:
- Vercel is great for frontend delivery
- long-running imports, ingestion jobs, and worker processes fit better outside Vercel

### Observability
- structured JSON logs
- request IDs / trace IDs where practical
- metrics endpoints if straightforward
- capture latency, errors, token usage, import outcomes, and ingestion outcomes

### Dev environment
- **Docker Compose** for local setup
- **Makefile** or task runner for common commands

---

## Architecture

### High-level system shape
The system should be organized into three main layers:

1. **Source Intake**
   - validate input
   - fetch or store raw files
   - create source records
   - enqueue downstream work

2. **Core Ingestion Pipeline**
   - parse the document
   - normalize text
   - chunk text
   - generate embeddings
   - persist chunks and metadata

3. **Retrieval + Answer Layer**
   - retrieve relevant chunks
   - filter by permissions
   - build a grounded prompt
   - generate an answer with citations

### Suggested components
1. **Web app**
   - login
   - upload/import UI
   - document list
   - query experience
   - citation/snippet display

2. **API service**
   - auth
   - `POST /documents/upload`
   - `POST /documents/import`
   - document listing
   - query endpoint
   - job status endpoints

3. **Source intake module**
   - manual upload adapter
   - remote file import adapter
   - later `s3_object` adapter
   - emits a canonical raw document asset

4. **Ingestion worker**
   - parse raw file
   - normalize text
   - chunk text
   - generate embeddings
   - persist chunks + metadata

5. **Database**
   - users
   - documents
   - document sources
   - chunks
   - query history
   - evaluations
   - permissions

6. **Object storage**
   - store uploaded or fetched raw files
   - act as the canonical source file location for processing

7. **Retrieval + answer service layer**
   - semantic search
   - optional keyword fallback later
   - prompt assembly
   - answer generation
   - citation mapping

### Canonical intake contract
Every source adapter should normalize its input into the same internal shape before the core pipeline runs.

That canonical shape should include:
- source type
- source reference
- import method (`push` or `pull`)
- owner/permission context
- canonical storage location
- MIME type
- source filename if available
- provenance metadata
- intake/import status

The core pipeline should only depend on this normalized contract.

### Why this structure matters
- new source types can be added without rewriting ingestion logic
- failures are easier to reason about because import and processing are separate
- manual upload and remote import become equivalent after normalization
- future re-sync work becomes easier because provenance already exists

---

## Data model (initial suggestion)

### users
- id
- email
- password_hash (or dev auth stub)
- role
- created_at

### documents
- id
- owner_user_id
- title
- source_filename
- canonical_storage_path
- mime_type
- lifecycle_status (`queued`, `fetching`, `processing`, `completed`, `failed`)
- created_at
- updated_at

### document_sources
- id
- document_id
- source_type (`manual_upload`, `remote_file`, `s3_object`)
- source_reference
- import_method (`push`, `pull`)
- provenance_json
- created_at

### document_permissions
- id
- document_id
- user_id
- access_level (`read`, `admin`)

### chunks
- id
- document_id
- chunk_index
- text
- token_count
- embedding (vector)
- metadata_json
- created_at

### queries
- id
- user_id
- question
- response_text
- latency_ms
- prompt_tokens
- completion_tokens
- total_tokens
- created_at

### citations
- id
- query_id
- chunk_id
- rank
- snippet_text

### import_jobs
- id
- document_source_id
- status (`queued`, `fetching`, `completed`, `failed`)
- fetched_storage_path
- error_message
- started_at
- finished_at

### ingestion_jobs
- id
- document_id
- status (`queued`, `processing`, `completed`, `failed`)
- error_message
- started_at
- finished_at

### evaluations (v2)
- id
- question
- expected_document_id (nullable)
- expected_answer_notes
- retrieval_score
- answer_score
- run_metadata_json

---

## Functional requirements

### 1. Authentication
Start simple, but not fake.
- email/password is acceptable for v1
- implement user identity properly enough to support ownership and document permissions
- support at least `user` and `admin` roles

### 2. Source intake
- support manual upload and one-time remote file import
- expose:
  - `POST /documents/upload`
  - `POST /documents/import`
- create document and source records before deep processing starts
- store uploaded files or fetch remote files into canonical object storage
- failures at the fetch/import stage must be visible to the user/developer
- no recurring sync, delta detection, or provider-specific OAuth in v1

### 3. Core ingestion pipeline
- the core pipeline must consume a canonical raw document asset, not source-specific input
- parse the raw file and extract usable text
- normalize text before chunking
- enqueue processing outside the request lifecycle
- update lifecycle and job status as work progresses

### 4. Chunking
- build a chunking strategy that is configurable
- store chunk boundaries and metadata
- keep chunk size / overlap easy to tune
- document the tradeoffs

Why this matters:
- chunking quality strongly affects retrieval quality
- chunk size is one of the most important tuning knobs in a RAG system

### 5. Embedding and indexing
- generate embeddings during ingestion
- store them in `pgvector`
- record model/provider used
- design so embeddings can be regenerated later if needed

Why this matters:
- embeddings let the system search by meaning
- indexing lets semantic retrieval happen quickly at query time

### 6. Retrieval
- perform semantic similarity search over chunks
- filter results by user/document permissions
- return top-k chunks with scores
- log retrieval metadata for debugging

### 7. Answer generation and citation mapping
- synthesize an answer only from retrieved context
- if evidence is weak, respond conservatively
- every answer should include citations tied to source chunks/documents
- include source snippets in the API response

Why this matters:
- this is the main defense against hallucination
- citations make the system more trustworthy and easier to debug

### 8. Query history
- persist questions and answers
- store latency and token usage if available
- make it inspectable for debugging

### 9. Observability
- structured logs for import, ingestion, retrieval, and answer generation
- capture failure reasons
- basic metrics preferred if easy
- include enough metadata to distinguish source failures from ingestion failures

---

## Evaluation requirements (important)
This project should include a lightweight but real evaluation framework.

### Create a small eval dataset
- 25-50 questions over a known set of documents
- include expected source document or relevant chunks where possible
- include some hard questions and some unanswerable questions
- include questions that should fail safely when evidence is weak

### Track useful metrics
- retrieval hit rate
- answer latency (p50/p95 if possible)
- citation coverage
- answer quality via manual rubric or lightweight heuristics
- import success rate
- ingestion success rate

### Deliverable
Include a script or command that runs the eval set and outputs a readable report.

---

## Suggested repo structure

```text
ai-document-platform/
  apps/
    web/
  backend/
    app/
      api/
      core/
      db/
      models/
      schemas/
      services/
        ingestion/
        retrieval/
        sources/
      workers/
      evals/
    tests/
    pyproject.toml
  docs/
    architecture.md
    concepts/
    decisions/
    plans/
  infra/
  .github/
    workflows/
  scripts/
  docker-compose.yml
  .pre-commit-config.yaml
  .env.example
  Makefile
  package.json
  pnpm-workspace.yaml
  README.md
```

Notes:
- `services/sources/` owns source adapters and intake logic
- `services/ingestion/` owns parsing, chunking, embedding, and chunk persistence
- `services/retrieval/` owns search, prompt assembly, and answer generation

---

## Implementation phases

### Phase 1 - foundation and manual upload
- scaffold the monorepo structure
- scaffold backend service
- scaffold Vercel-hosted web app shell
- Postgres + pgvector setup
- Redis/job queue wiring
- object storage setup for raw files
- auth basics
- manual upload endpoint
- canonical document + source record creation

Learning focus:
- API design
- storage boundaries
- background job processing
- data modeling

### Phase 2 - core AI pipeline
- parsing + text normalization
- chunking
- embeddings + vector search
- question answering with citations
- document listing and query UI

Learning focus:
- chunking tradeoffs
- embeddings
- indexing
- retrieval
- grounded prompting

### Phase 3 - external import module
- `POST /documents/import`
- remote file fetch into object storage
- import job tracking
- provenance tracking
- consistent status handling for import vs ingestion

Learning focus:
- source abstraction
- pull-based ingestion
- idempotency
- retry-safe workflow design

### Phase 4 - platform polish
- RBAC/document permissions
- query history
- structured logging
- error handling and retry paths
- evaluation dataset
- eval runner
- deployment instructions

Learning focus:
- observability
- evaluation
- production hardening
- deployment architecture

### Phase 5 - readiness and productization
- README with screenshots
- architecture diagram
- improve admin/dev visibility
- prepare for future connectors

Learning focus:
- communication
- product thinking
- operational readiness

---

## Engineering quality bar
The codebase should reflect strong engineering judgment:
- clean separation of concerns
- typed interfaces where practical
- minimal but solid tests
- sensible configuration management
- good README and local setup
- no unnecessary abstractions
- no hype-driven framework sprawl
- module boundaries should be obvious and explainable

---

## Stretch goals
If the MVP is complete, consider:
- direct S3 bucket/prefix import
- manual re-import or re-sync
- hybrid retrieval (keyword + semantic)
- reranking
- OCR for image-based PDFs
- structured extraction workflows
- per-document summarization
- admin dashboard for ingestion/query metrics
- OpenTelemetry tracing
- document collections / workspaces
- provider-native connectors such as GitHub or Google Drive

---

## What to optimize for
Optimize for:
1. **clarity**
2. **correctness**
3. **defensibility in interviews**
4. **production-style architecture**
5. **incremental delivery**
6. **learnability**

Do **not** optimize for flashy demos that are brittle or impossible to explain.

---

## Deliverables expected from Codex
Please help me build this project in an iterative, production-minded way.

### Start by doing the following
1. Propose a concrete architecture for this stack.
2. Scaffold the repository and local development environment.
3. Create the backend foundation first.
4. Add Docker Compose for Postgres, pgvector, Redis, and local object storage if useful.
5. Implement the first vertical slice:
   - auth stub or basic auth
   - `POST /documents/upload`
   - canonical raw asset creation
   - async ingestion job
   - chunk persistence
   - semantic retrieval
   - answer endpoint with citations
6. Implement the second vertical slice:
   - `POST /documents/import`
   - remote file fetch
   - source provenance and import job tracking
7. Add a README with setup and architecture notes.
8. Suggest a small eval dataset format and runner design.

When making tradeoffs, prefer the simpler solution that still looks like real engineering.
