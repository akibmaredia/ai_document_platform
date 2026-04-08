# Source Intake

## What it is
Source intake is the part of the system where documents first enter the platform.

## Why it matters in this project
We want more than one way to get documents into the system:
- manual browser upload
- one-time remote import from a presigned URL or remote file URL
- later, S3-style imports and other connectors

## Push vs pull
- `push`: the user uploads the file directly to the platform
- `pull`: the platform fetches the file from another location

Both should end up in the same downstream pipeline.

## Responsibilities
Source intake should:
- validate the incoming source
- create the document and source records
- store or fetch the raw file into canonical storage
- enqueue the next job

## What it should not do
Source intake should not do:
- parsing
- chunking
- embeddings
- retrieval

Those belong to the core ingestion pipeline.

