# Calculator Plugin

A Claude Code plugin that provides step-by-step calculation assistance for arithmetic, algebra, unit conversions, financial math, and statistics.

## Installation

```
/plugin install calculator@claude-plugins-official
```

## Features

- **Arithmetic** — PEMDAS/BODMAS order of operations, exponents, roots, factorials
- **Algebra** — Solve for variables, expand/factor expressions, simplify fractions
- **Percentages** — Tips, discounts, percentage change, percentage of total
- **Unit conversions** — Length, mass, temperature, speed, volume, data sizes
- **Financial math** — Simple/compound interest, loan payments, ROI, NPV
- **Statistics** — Mean, median, mode, variance, standard deviation

## Usage

### Slash Command

Use `/calculate` for a direct calculation:

```
/calculate 3 + 4 × (2 − 1)^2
/calculate 15% of 240
/calculate 5 miles to km
/calculate $5,000 at 7% compounded monthly for 10 years
/calculate mean and std dev of [4, 8, 15, 16, 23, 42]
```

### Natural Language (Skill)

The calculator skill activates automatically when you ask math questions in conversation:

> "What is 15% of 240?"
> "How much would I pay monthly on a $20,000 loan at 6% APR over 5 years?"
> "Convert 98.6°F to Celsius"
> "Solve 2x + 5 = 13"

## Output Format

Every calculation shows:
1. The restated expression
2. Numbered steps with intermediate results
3. A clearly marked final answer with units
4. Notes on rounding or assumptions

## Plugin Structure

```
calculator/
├── .claude-plugin/
│   └── plugin.json
├── commands/
│   └── calculate.md          # /calculate command
├── skills/
│   └── calculator/
│       ├── SKILL.md           # Auto-activated skill
│       └── references/
│           ├── operations.md  # Notation, formulas, conversion factors
│           └── examples.md    # Worked examples
└── README.md
```
