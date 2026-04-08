# Citation Mapping

## What it is
Citation mapping is the process of tying an answer back to the chunks or source snippets that support it.

## Why it matters
Citations make the system more trustworthy and easier to debug.
They also let the user inspect the evidence behind the answer.

## Simple v1 version
In a first version, citation mapping can be:
- keep track of the retrieved chunks
- return chunk IDs, document IDs, and source snippets with the answer

## More advanced versions
Later systems may try to align specific answer claims to specific citations, but that is not required for v1.

## Good v1 goal
Every answer should expose enough source detail for the user to inspect the evidence.

