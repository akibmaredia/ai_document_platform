# Grounded Generation

## What it is
Grounded generation means asking the model to answer using retrieved source material rather than relying on the model's general memory.

## Why it matters
The system is supposed to answer from user documents, not from whatever the model already knows.

## In this project
The prompt should:
- include the retrieved context
- instruct the model to stay within that context
- ask for a conservative answer when evidence is weak

## Good v1 goal
- answers should be based on retrieved chunks
- the response should include citations or snippet references
- unsupported claims should be avoided

