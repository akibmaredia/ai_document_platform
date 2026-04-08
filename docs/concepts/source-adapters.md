# Source Adapters

## What they are
A source adapter is a small module that knows how to accept one kind of input and normalize it into a shared internal format.

## Why they matter
Without adapters, every new source type tends to leak custom behavior into the pipeline.
That creates a lot of branching logic and makes the system harder to extend.

## Examples in this project
- `manual_upload`
- `remote_file`
- later `s3_object`

## What an adapter should do
- validate the source input
- capture provenance information
- produce a canonical raw document asset
- record source-specific metadata

## What an adapter should not do
- own chunking logic
- own embedding logic
- change retrieval behavior

The adapter boundary is useful because it lets the core pipeline stay source-agnostic.

