---
description: Evaluate an arithmetic, algebraic, unit-conversion, financial, or statistics expression and show step-by-step working
argument-hint: <expression or word problem>
allowed-tools: []
---

# /calculate — Calculator Command

Evaluate the expression or word problem the user provided and show full working.

## Input

The user invoked this command with: $ARGUMENTS

## Instructions

1. Parse `$ARGUMENTS` as a mathematical expression, word problem, or conversion request.
2. If `$ARGUMENTS` is empty, respond:
   > Usage: `/calculate <expression>`
   > Examples: `/calculate 15% of 240`, `/calculate 1500 * (1 + 0.05)^10`, `/calculate 5 miles to km`
3. Otherwise, apply the **calculator skill** fully:
   - Restate the problem.
   - Show every step with intermediate results.
   - Output `**Answer: <value> <unit>**` as the final line.
   - Add a note if you round or make assumptions.

## Output Format

```
**Expression:** <restated problem>

**Step-by-step:**
Step 1: ...  →  ...
Step 2: ...  →  ...
...

**Answer: <value> <unit>**
```

Keep the output concise — one line per step. Do not add explanatory prose unless the user asked for an explanation.
