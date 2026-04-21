# Notation and Operation Reference

## Arithmetic Operator Precedence (PEMDAS/BODMAS)

1. Parentheses / Brackets
2. Exponents / Orders (`^`, `**`, `√`, `!`)
3. Multiplication and Division (left to right)
4. Addition and Subtraction (left to right)

## Standard Notation Used in Step Outputs

| Notation | Meaning |
|---|---|
| `×` or `*` | Multiplication |
| `÷` or `/` | Division |
| `^n` | Exponent (raise to power n) |
| `√x` | Square root of x |
| `∛x` | Cube root of x |
| `n!` | Factorial of n |
| `|x|` | Absolute value of x |
| `log(x)` | Base-10 logarithm |
| `ln(x)` | Natural logarithm (base e) |
| `mod` | Modulo (remainder after division) |

## Common Unit Conversions

### Length
- 1 mile = 1.60934 km
- 1 foot = 0.3048 m
- 1 inch = 2.54 cm
- 1 yard = 0.9144 m

### Mass / Weight
- 1 pound (lb) = 0.453592 kg
- 1 ounce (oz) = 28.3495 g
- 1 stone = 6.35029 kg

### Temperature
- °C to °F: `(C × 9/5) + 32`
- °F to °C: `(F − 32) × 5/9`
- °C to K: `C + 273.15`

### Volume
- 1 US gallon = 3.78541 L
- 1 US fluid oz = 29.5735 mL
- 1 cup = 236.588 mL
- 1 liter = 1000 mL

### Speed
- 1 mph = 1.60934 km/h
- 1 knot = 1.852 km/h
- 1 m/s = 3.6 km/h

### Data
- 1 KB = 1024 bytes
- 1 MB = 1024 KB
- 1 GB = 1024 MB
- 1 TB = 1024 GB

## Financial Formulas

### Simple Interest
```
I = P × r × t
A = P + I
```
Where P = principal, r = annual rate (decimal), t = time in years.

### Compound Interest
```
A = P × (1 + r/n)^(n×t)
```
Where n = compounding periods per year.

### Loan Monthly Payment (Amortization)
```
M = P × [r(1+r)^n] / [(1+r)^n − 1]
```
Where r = monthly rate, n = total months.

### ROI
```
ROI = (Net Profit / Cost) × 100%
```

### NPV
```
NPV = Σ [Ct / (1+r)^t]  for t = 0 to n
```

## Statistics Formulas

### Mean
```
μ = (Σ xᵢ) / n
```

### Variance (population)
```
σ² = Σ(xᵢ − μ)² / n
```

### Standard Deviation
```
σ = √σ²
```

### Median
Sort values; take middle value (or average of two middle values if n is even).

### Percentage Change
```
% change = ((new − old) / |old|) × 100%
```
