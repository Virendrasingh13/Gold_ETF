# Gold ETF Analysis - Chart Interpretation Guide

## 1. Daily Price Comparison (Dual Y-Axis)

### What it shows:
- **Left Y-axis**: Gold Spot Price (₹/10g) - the actual market price of physical gold
- **Right Y-axis**: ETF Prices (₹) - the trading price of Gold ETF units
- Displays price movements over time for Gold Spot and three ETFs (Nippon, Kotak, SBI)

### Why Dual Y-Axis?
- Gold spot prices are ~100x higher than ETF prices (e.g., ₹1600 vs ₹16)
- Using dual axes allows us to see all price trends clearly without one overshadowing others

### Key Interpretations:
- **Parallel Movement**: If all lines move in the same direction, it indicates good ETF tracking
- **Divergence**: When ETF lines deviate from gold spot, it suggests tracking errors or market inefficiencies
- **Volatility Patterns**: Steeper slopes indicate higher price volatility
- **Trend Analysis**: Upward trends show gold appreciation; downward trends show depreciation

### What to look for:
✓ Do ETF prices follow gold spot price movements?
✓ Are there any periods where ETFs deviate significantly?
✓ Which ETF tracks gold most closely?

---

## 2. Normalized Prices (Base = 100)

### What it shows:
- All prices are indexed to 100 at the starting date
- Shows **relative performance** rather than absolute prices
- Allows direct comparison despite different price scales

### Formula:
```
Normalized Price = (Current Price / Starting Price) × 100
```

### Key Interpretations:
- **Above 100**: Asset has gained value since start date
- **Below 100**: Asset has lost value since start date
- **Overlapping Lines**: Indicates perfect tracking between gold and ETFs
- **Separation**: Shows which assets have outperformed or underperformed

### What to look for:
✓ Do all lines overlap? (Perfect tracking would show exact overlap)
✓ Which ETF's growth pattern matches gold spot most closely?
✓ Are there periods of significant divergence?

### Example:
If Gold Spot = 120 and Nippon ETF = 118:
- Gold gained 20% from start
- Nippon ETF gained 18% from start
- 2% tracking difference exists

---

## 3. Daily Returns Comparison

### What it shows:
- **Daily Returns (%)** = Percentage change in price from previous day
- Measures day-to-day volatility and price movements
- Shows how returns fluctuate for gold and each ETF

### Formula:
```
Daily Return (%) = [(Today's Price - Yesterday's Price) / Yesterday's Price] × 100
```

### Key Interpretations:
- **Positive Returns**: Price increased (gains)
- **Negative Returns**: Price decreased (losses)
- **Overlapping Lines**: Indicates synchronized movements (good tracking)
- **Spikes**: Show high volatility days
- **Amplitude**: Larger fluctuations = higher volatility/risk

### What to look for:
✓ Do ETF returns closely mirror gold returns?
✓ Are there days with extreme divergence?
✓ Which ETF shows the least deviation from gold returns?
✓ Overall volatility patterns (market uncertainty periods)

### Investment Insight:
- Perfect tracking = ETF returns should match gold returns daily
- Large deviations indicate tracking errors or fund management issues

---

## 4. Rolling Correlation (30-Day Window)

### What it shows:
- **Correlation coefficient** between gold spot returns and ETF returns
- Calculated over a 30-day rolling window
- Ranges from -1 to +1

### Interpretation Scale:
- **+1.0**: Perfect positive correlation (moves exactly with gold)
- **+0.7 to +1.0**: Strong positive correlation (excellent tracking)
- **+0.4 to +0.7**: Moderate positive correlation (acceptable tracking)
- **0 to +0.4**: Weak correlation (poor tracking)
- **Negative**: Inverse relationship (very poor tracking)

### Key Interpretations:
- **Higher correlation = Better tracking performance**
- **Stable high correlation**: Consistent fund management
- **Fluctuating correlation**: Inconsistent tracking, potential issues
- **Declining correlation**: Deteriorating tracking quality

### What to look for:
✓ Which ETF maintains the highest correlation?
✓ Are correlations stable over time or fluctuating?
✓ Any periods of sharp correlation drops? (Investigate why)
✓ Long-term correlation trends

### Best Case Scenario:
- Correlation consistently above 0.9
- Minimal fluctuation over time
- Quick recovery from any dips

---

## 5. Rolling Volatility (30-Day Standard Deviation)

### What it shows:
- **Standard deviation** of returns over 30-day rolling window
- Measures price fluctuation intensity (risk)
- Higher volatility = Higher risk/uncertainty

### Formula:
```
Volatility = Standard Deviation of Daily Returns (30 days)
```

### Key Interpretations:
- **Higher Volatility**: More price fluctuation, higher risk, potential for higher gains/losses
- **Lower Volatility**: More stable prices, lower risk, predictable returns
- **Parallel Lines**: Gold and ETF share similar risk profiles (good tracking)
- **Spikes**: Market uncertainty, crisis periods, or major events

### What to look for:
✓ Do ETF volatility patterns match gold spot volatility?
✓ Which ETF has the most stable volatility?
✓ Are there periods of extreme volatility? (Market stress)
✓ Volatility trends over time

### Investment Insight:
- **For Risk-Averse Investors**: Choose ETF with lowest, most stable volatility
- **For Risk-Takers**: Higher volatility = potential for higher returns
- **ETF should mirror gold's volatility** for proper tracking

---

## 6. ETF Tracking Error

### What it shows:
- **Tracking Error** = Standard deviation of (Gold Returns - ETF Returns)
- Measures how much ETF deviates from gold spot performance
- Lower tracking error = Better tracking quality

### Formula:
```
Tracking Error = Std Dev(Gold Return - ETF Return) over 30 days
```

### Key Interpretations:
- **Low Tracking Error (<1%)**: Excellent tracking
- **Moderate Tracking Error (1-2%)**: Acceptable tracking
- **High Tracking Error (>2%)**: Poor tracking, avoid
- **Stable Low TE**: Consistent fund management
- **Increasing TE**: Deteriorating fund quality

### What to look for:
✓ Which ETF has the **lowest** tracking error?
✓ Is tracking error stable or increasing over time?
✓ Any sudden spikes? (Investigate causes)
✓ Long-term tracking error trends

### Why it matters:
- Tracking error directly impacts returns
- High TE means investors don't get gold's actual performance
- Indicates expense ratio impact, liquidity issues, or management problems

### Best ETF Characteristics:
- Tracking error consistently below 1%
- Minimal fluctuation
- Stable over long periods

---

## 7. Cumulative Returns

### What it shows:
- **Total return** since the starting date
- Compounds daily returns over time
- Shows wealth accumulation from initial investment

### Formula:
```
Cumulative Return = [(1 + R₁) × (1 + R₂) × ... × (1 + Rₙ)] - 1
Where R = Daily Return
```

### Key Interpretations:
- **Upward Trending**: Positive wealth growth
- **Downward Trending**: Loss of investment value
- **Overlapping Lines**: Perfect return matching (ideal tracking)
- **Separation**: Performance gap between gold and ETFs

### What to look for:
✓ Which ETF's cumulative return matches gold spot most closely?
✓ Final cumulative return comparison (total gain/loss)
✓ Consistent gaps or convergence over time?
✓ Recovery patterns after market downturns

### Investment Insight:
- **Perfect ETF would have identical cumulative return to gold**
- Gaps represent **opportunity cost** of choosing one over another
- Shows long-term tracking quality

### Example:
If Gold Cumulative Return = +15% and ETF = +14.5%:
- ₹100,000 in gold → ₹115,000
- ₹100,000 in ETF → ₹114,500
- ₹500 lost due to tracking error

---

## 8. ETF Performance Ranking

### What it shows:
- **Average Correlation**: Mean correlation over entire period (higher is better)
- **Average Tracking Error**: Mean tracking error over entire period (lower is better)
- Comparative ranking of all three ETFs

### How to interpret the table:
1. **Best Correlation**: Closest to 1.0 (perfect tracking)
2. **Lowest Tracking Error**: Indicates most efficient tracking
3. **Green Highlighting**: Best performer in each metric

### Decision Making:
```
Best ETF = Highest Correlation + Lowest Tracking Error
```

### What to look for:
✓ Which ETF ranks #1 in both metrics?
✓ Trade-offs between correlation and tracking error
✓ Consistency of performance

### Winner Announcement:
The dashboard highlights the **Best Tracking ETF** based on:
- Superior correlation (tracks gold movements closely)
- Minimal tracking error (reliable returns)

---

## Overall Investment Recommendations

### For Conservative Investors:
- Choose ETF with **lowest tracking error**
- Look for **stable, high correlation**
- Prefer **lower volatility** ETF

### For Active Traders:
- Monitor **daily returns** for entry/exit points
- Watch **volatility spikes** for trading opportunities
- Use **normalized prices** for performance comparison

### For Long-term Investors:
- Focus on **cumulative returns**
- Analyze **long-term correlation trends**
- Choose ETF with **consistent tracking over years**

### Red Flags to Avoid:
⚠️ Declining correlation over time
⚠️ Increasing tracking error
⚠️ Frequent large deviations from gold returns
⚠️ Higher volatility than gold spot
⚠️ Significant cumulative return gaps

---

## Summary of Key Metrics

| Metric | Good Range | Interpretation |
|--------|-----------|----------------|
| Correlation | > 0.9 | Excellent tracking |
| Tracking Error | < 1% | Minimal deviation |
| Volatility Match | Similar to gold | Proper risk reflection |
| Cumulative Return Gap | < 1% | Cost-effective tracking |

---

## Conclusion

This dashboard provides a comprehensive view of:
1. **Price Behavior**: How ETFs track gold prices
2. **Risk Analysis**: Volatility and stability metrics
3. **Performance Comparison**: Which ETF performs best
4. **Investment Decision Support**: Data-driven ETF selection

**The best Gold ETF is one that:**
- Maintains high correlation with gold spot (>0.9)
- Has low tracking error (<1%)
- Shows consistent performance over time
- Matches gold's volatility patterns
- Delivers cumulative returns closest to gold spot

Use these charts together to make informed investment decisions!
