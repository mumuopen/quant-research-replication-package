# Synthetic Alpha Library Redundancy Report

## Scope

- Synthetic seed: `20261229`
- Days: `500`
- Signals: `20`
- Reference line: `0.7`

## Correlation Summary

- Mean pairwise correlation: **0.105**
- Within-family mean: **0.637**
- Cross-family mean: **0.005**
- Pairs below 0.10: **160 / 190**
- Negative pairs: **64**

## Effective Breadth

- Equal-volatility approximation: **6.680**
- Realized equal-weight breadth: **6.642**

The equal-volatility figure is a portfolio-width proxy, not a count of independent signals.

## Signals Above Reference Line

- `F2_overnight_intraday_M2` (F2_overnight_intraday): 0.708
- `F2_overnight_intraday_M3` (F2_overnight_intraday): 0.708

## Highest Correlation Pairs

- `F2_overnight_intraday_M2` vs `F2_overnight_intraday_M3`: 0.708 (same family)
- `F2_overnight_intraday_M1` vs `F2_overnight_intraday_M3`: 0.694 (same family)
- `F2_overnight_intraday_M3` vs `F2_overnight_intraday_M4`: 0.680 (same family)
- `F2_overnight_intraday_M1` vs `F2_overnight_intraday_M2`: 0.677 (same family)
- `F1_price_reversal_M2` vs `F1_price_reversal_M4`: 0.674 (same family)
- `F2_overnight_intraday_M2` vs `F2_overnight_intraday_M4`: 0.666 (same family)
- `F4_liquidity_M2` vs `F4_liquidity_M4`: 0.665 (same family)
- `F1_price_reversal_M2` vs `F1_price_reversal_M3`: 0.662 (same family)
- `F1_price_reversal_M1` vs `F1_price_reversal_M4`: 0.658 (same family)
- `F1_price_reversal_M1` vs `F1_price_reversal_M3`: 0.654 (same family)

## Boundary

This report uses synthetic data only. It demonstrates process discipline and reproducibility, not profitability or live performance.
