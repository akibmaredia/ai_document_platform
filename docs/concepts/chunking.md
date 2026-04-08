# Chunking

## What it is
Chunking is the process of breaking a document into smaller pieces that can be embedded, indexed, retrieved, and cited.

## Why it matters
Chunking is one of the most important quality levers in a RAG system.
If chunking is poor, retrieval is usually poor too.

## Common strategies
- fixed-size chunks by characters
- fixed-size chunks by tokens
- structure-aware chunks by headings or paragraphs
- overlapping chunks to preserve nearby context

## Tradeoffs
- chunks that are too small lose context
- chunks that are too large reduce retrieval precision
- too much overlap increases storage and cost

## Good v1 approach
Start with a simple configurable chunker:
- token-aware or character-based chunks
- small overlap
- metadata about chunk order and source position

Make it easy to tune later.

