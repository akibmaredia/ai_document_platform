# Vector Search

## What it is
Vector search is the process of comparing one embedding against many stored embeddings and finding the closest matches.

## Why it matters
This is the core search mechanism behind semantic retrieval in the platform.

## How it works at a high level
1. embed the user's question
2. compare that vector to stored chunk vectors
3. rank chunks by similarity
4. return the best candidates

## Why it is different from keyword search
Keyword search looks for literal word overlap.
Vector search looks for semantic similarity.

## Good v1 goal
Use vector search as the default retrieval path.
Keyword or hybrid search can come later if needed.

