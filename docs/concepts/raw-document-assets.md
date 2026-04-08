# Raw Document Assets

## What they are
A raw document asset is the canonical stored file that the rest of the ingestion pipeline operates on.

## Why this matters
Once a file becomes a raw document asset, the core pipeline should not care whether it came from:
- a browser upload
- a remote file URL
- an S3 object

## Typical fields
- canonical storage path
- file name
- MIME type
- owner or tenant context
- source type
- source reference
- provenance metadata
- lifecycle status

## Why this boundary is useful
- it separates source-specific logic from generic processing
- it makes retries easier to reason about
- it prepares the system for future re-import and sync behavior

