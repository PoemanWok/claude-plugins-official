---
name: calculator
description: This skill should be used when the user asks to "calculate", "compute", "solve", "evaluate", "what is X", "how much is", "convert", mentions arithmetic operations like addition, subtraction, multiplication, division, exponents, square roots, or asks about percentages, ratios, unit conversions, financial math (interest, loans, ROI), statistics (mean, median, standard deviation), or algebraic expressions.
version: 1.0.0
---

# Calculator Skill

Provides structured calculation assistance covering arithmetic, algebra, unit conversion, financial math, and statistics.

## Behavior

When this skill applies, you must:

1. **Restate** the expression or problem clearly before solving.
2. **Show your work** — lay out each step on its own line using the formats in `references/operations.md`.
3. **Box the final answer** using `**Answer: <value> <unit>**`.
4. **Sanity-check** the result (order of magnitude, units balance, sign makes sense).
5. If the user's input is ambiguous (e.g. `6/2(1+2)`), state the ambiguity and solve both interpretations.
6. Never silently round — if you round or truncate, say so and give the full precision value in a note.

## Supported Calculation Types

| Category | Examples |
|---|---|
| Arithmetic | `3 + 4 × (2 − 1)^2`, `√144`, `7!` |
| Algebra | Solve for x, expand/factor polynomials, simplify fractions |
| Percentages | Tips, discounts, percentage change, percentage of total |
| Unit conversion | Length, mass, temperature, speed, volume, area, data sizes |
| Financial | Simple/compound interest, loan payments, ROI, NPV |
| Statistics | Mean, median, mode, variance, standard deviation |

See `references/operations.md` for notation conventions and `references/examples.md` for worked examples.

## Step-by-Step Format

```
Problem: <restate the problem>

Step 1: <operation>   → <intermediate result>
Step 2: <operation>   → <intermediate result>
...

**Answer: <final value> <unit if applicable>**

Note: <rounding, assumptions, or caveats if any>
```

## Error Handling

- **Division by zero**: Explain that the expression is undefined.
- **Imaginary results**: Acknowledge and provide the complex result where appropriate, or explain if only real answers are expected.
- **Missing units**: Ask the user to clarify, or state the assumed unit explicitly.
- **Overflow / very large numbers**: Use scientific notation and note it.
