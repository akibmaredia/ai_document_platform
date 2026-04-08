# Embeddings

## What they are
Embeddings are numeric vector representations of text.

Texts with similar meaning should have embeddings that are closer together in vector space.

## Why they matter
Embeddings power semantic search.
They let the system find relevant text even when the wording does not match exactly.

## Example
These questions should land near similar chunks:
- "How do I reset my password?"
- "What are the account recovery steps?"

## How they fit here
In this project:
1. each chunk gets embedded during ingestion
2. a user's question gets embedded at query time
3. the system compares those vectors to find relevant chunks

## Good v1 goal
- store embeddings for every chunk
- record which embedding model generated them
- make regeneration possible later if models change

