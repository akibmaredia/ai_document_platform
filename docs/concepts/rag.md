# RAG

## What it is
RAG stands for **retrieval-augmented generation**.

It means:
1. retrieve relevant source material
2. give that material to the model
3. ask the model to answer using that material

## Why it matters in this project
This platform is not trying to make the model answer from general world knowledge.
It is trying to answer from uploaded and imported documents that belong to the user or team.

## Pipeline view
In this project, RAG looks like:
1. intake the document
2. parse it into text
3. chunk the text
4. embed and index the chunks
5. retrieve the best chunks for a question
6. generate an answer with citations

## Why not just ask the model directly
- the model may not know the document
- the model may answer confidently but incorrectly
- internal or private documents will not be in the model's training data
- citations are much harder without retrieval

## What good looks like for v1
- answers come from retrieved chunks
- weak evidence leads to a conservative answer
- citations point back to the source document and snippet

