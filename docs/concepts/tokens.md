# Tokens

## What they are
Tokens are the smaller pieces of text that language models process internally.

They are not exactly the same as words.

## Why they matter
- model context limits are measured in tokens
- prompt cost is usually measured in tokens
- chunk sizing is often easier to reason about in tokens than characters

## Practical impact in this project
Tokens affect:
- chunk size
- overlap size
- how many retrieved chunks fit into the prompt
- answer latency and cost

## Good mental model
Treat tokens as the model's input budget.
If you overspend that budget, prompts get expensive or fail to fit.

