# Parsing

## What it is
Parsing means extracting usable text from the raw file.

## Examples
- reading text from Markdown
- reading text from plain text files
- extracting text from a PDF

## Why it matters
Everything downstream depends on the parsed text being clean enough to chunk and search.
Bad parsing often causes bad retrieval.

## Typical outputs
- normalized text
- document-level metadata
- sometimes page numbers or section markers

## Common challenges
- PDFs often contain broken line breaks
- tables may not extract cleanly
- image-based PDFs may need OCR later

## Good v1 goal
Support text, Markdown, and text-based PDFs well enough to build the retrieval pipeline.

