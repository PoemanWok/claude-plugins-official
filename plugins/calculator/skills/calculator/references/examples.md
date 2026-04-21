# Worked Examples

## Arithmetic

**Input:** `3 + 4 × (2 − 1)^2`

```
Expression: 3 + 4 × (2 − 1)^2

Step 1: Evaluate parentheses   (2 − 1)  →  1
Step 2: Apply exponent         1^2      →  1
Step 3: Multiply               4 × 1    →  4
Step 4: Add                    3 + 4    →  7

**Answer: 7**
```

---

## Percentage

**Input:** `15% of 240`

```
Expression: 15% of 240

Step 1: Convert percent to decimal   15 / 100  →  0.15
Step 2: Multiply                     0.15 × 240  →  36

**Answer: 36**
```

---

## Unit Conversion

**Input:** `5 miles to km`

```
Expression: 5 miles → kilometers

Step 1: Conversion factor   1 mile = 1.60934 km
Step 2: Multiply            5 × 1.60934  →  8.0467

**Answer: 8.047 km**
Note: Rounded to 4 significant figures; exact value is 8.04670 km.
```

---

## Temperature Conversion

**Input:** `98.6°F to Celsius`

```
Expression: 98.6 °F → °C

Step 1: Apply formula   (F − 32) × 5/9
Step 2: Subtract 32     98.6 − 32  →  66.6
Step 3: Multiply        66.6 × 5/9  →  37

**Answer: 37 °C**
```

---

## Compound Interest

**Input:** `$5,000 invested at 7% annual interest compounded monthly for 10 years`

```
Expression: A = P(1 + r/n)^(n×t)
  P = 5000, r = 0.07, n = 12, t = 10

Step 1: Monthly rate         r/n = 0.07/12  →  0.005833...
Step 2: Total periods        n×t = 12×10    →  120
Step 3: Base                 1 + 0.005833   →  1.005833
Step 4: Exponent             1.005833^120   →  2.00966
Step 5: Multiply principal   5000 × 2.00966 →  10,048.31

**Answer: $10,048.31**
Note: Rounded to the nearest cent.
```

---

## Statistics

**Input:** `mean and standard deviation of [4, 8, 15, 16, 23, 42]`

```
Dataset: [4, 8, 15, 16, 23, 42]   n = 6

Step 1: Sum               4+8+15+16+23+42  →  108
Step 2: Mean (μ)          108 / 6          →  18

Step 3: Squared deviations
  (4−18)²  = (−14)² = 196
  (8−18)²  = (−10)² = 100
  (15−18)² = (−3)²  = 9
  (16−18)² = (−2)²  = 4
  (23−18)² = 5²     = 25
  (42−18)² = 24²    = 576

Step 4: Variance (population)   (196+100+9+4+25+576) / 6  →  910/6  →  151.67
Step 5: Standard deviation      √151.67  →  12.32

**Answer: Mean = 18, Standard Deviation ≈ 12.32**
Note: Population standard deviation used; sample SD would use n−1 = 5, giving σ_s ≈ 13.50.
```

---

## Loan Payment

**Input:** `Monthly payment on a $20,000 car loan at 6% APR over 5 years`

```
Expression: M = P × [r(1+r)^n] / [(1+r)^n − 1]
  P = 20000, annual rate = 6%, n = 60 months

Step 1: Monthly rate     r = 0.06/12  →  0.005
Step 2: (1+r)^n          1.005^60     →  1.34885
Step 3: Numerator        0.005 × 1.34885  →  0.0067443
Step 4: Denominator      1.34885 − 1      →  0.34885
Step 5: Factor           0.0067443 / 0.34885  →  0.019333
Step 6: Payment          20000 × 0.019333  →  386.66

**Answer: $386.66 / month**
Note: Total paid over 60 months = $23,199.60; total interest = $3,199.60.
```
