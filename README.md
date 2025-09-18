# Financial Data Missing Value Handling and Correlation Analysis

## Overview
This project analyzes the impact of missing data handling techniques on the correlation between Apple (AAPL) and Microsoft (MSFT) stock prices. Techniques include deletion, mean imputation, forward-fill, and interpolation.

## Dataset
- Source: Yahoo Finance (via yfinance library).
- Instruments: AAPL and MSFT closing prices (last 1 year).
- Missing Data: Artificially introduced to simulate market closures/errors.
### Missing Values Details
The raw dataset from Yahoo Finance does not have explicit missing values (NaN), as it only includes trading days. However, in a time series context, non-trading days (e.g., weekends, holidays) represent "missing" data points due to market closures. To simulate collection errors and ensure missing values for the analysis, the code artificially introduces 5% random NaN. This fulfills the problem requirements: it's a financial dataset (stock prices) with missing data points (natural gaps plus simulated errors), allowing application of the specified techniques and correlation comparison between two instruments.

## Techniques Applied
1. **Deletion**: Remove rows with NaN.
2. **Mean Imputation**: Replace NaN with column mean.
3. **Forward-Fill**: Propagate last known value.
4. **Interpolation**: Linear interpolation.

## Results
- Correlations vary by technique (e.g., deletion may reduce sample size, affecting correlation).
- Plots: `correlation_comparison.png` shows original data and correlation bar chart.

## Setup
1. Ensure Python is installed (version 3.6 or higher recommended).
2. Install dependencies using pip:
   - `pip install yfinance` (for downloading financial data from Yahoo Finance).
   - `pip install pandas numpy matplotlib` (for data manipulation, numerical operations, and plotting).
   - Alternatively, install all at once: `pip install yfinance pandas numpy matplotlib`.
3. If using a virtual environment, activate it first (e.g., `python -m venv env` then `env\Scripts\activate` on Windows).
4. Run `main.py` to execute analysis and generate plots.

## Presentation Notes
- Use plots to explain how techniques alter data and correlations.
- Highlight real-world implications (e.g., forward-fill for time series).
