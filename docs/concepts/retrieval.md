# Retrieval

## What it is
Retrieval is the broader process of selecting the most relevant chunks for a question.

Vector search is part of retrieval, but retrieval usually includes more than just similarity ranking.

## Typical retrieval steps
1. embed the query
2. search the vector index
3. filter by access permissions
4. rank the top chunks
5. pass those chunks into answer generation

## Why it matters
If the wrong chunks are retrieved, the answer step has weak or misleading evidence.

## Good v1 goal
- retrieve the top-k chunks
- include scores and chunk references
- log what was retrieved for debugging

