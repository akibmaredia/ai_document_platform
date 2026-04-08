# Hallucinations

## What they are
A hallucination is when a model outputs something unsupported, invented, or false.

## Why they matter here
This platform is only useful if users can trust the answer enough to verify it.

## Common causes
- weak retrieval
- poor chunking
- missing context
- prompts that encourage overconfident answers

## Main defenses in this project
- strong retrieval
- grounded prompts
- visible citations
- conservative fallback behavior when evidence is weak

## Good v1 goal
If the system is not confident, it should say so rather than guessing.

