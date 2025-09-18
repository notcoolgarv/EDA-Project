import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import os  # Add this import for directory creation

# Download data for AAPL and MSFT (last 1 year)
end_date = datetime.now()
start_date = end_date - timedelta(days=365)
data = yf.download(['AAPL', 'MSFT'], start=start_date, end=end_date)['Close']

# Introduce artificial missing values (simulate 5% random missing)
np.random.seed(42)
mask = np.random.rand(*data.shape) < 0.05
data[mask] = np.nan

# Function to apply techniques and compute correlation
def apply_technique(df, method):
    if method == 'deletion':
        return df.dropna()
    elif method == 'mean_imputation':
        return df.fillna(df.mean())
    elif method == 'forward_fill':
        return df.fillna(method='ffill')
    elif method == 'interpolation':
        return df.interpolate(method='linear')

# Techniques
techniques = ['deletion', 'mean_imputation', 'forward_fill', 'interpolation']
correlations = {}

for tech in techniques:
    processed_data = apply_technique(data.copy(), tech)
    if processed_data.empty or len(processed_data) < 2:
        corr = np.nan  # Handle cases with insufficient data
    else:
        corr = processed_data['AAPL'].corr(processed_data['MSFT'])
    correlations[tech] = corr
    print(f"{tech}: Correlation = {corr:.4f}" if not np.isnan(corr) else f"{tech}: Insufficient data for correlation")

# Plot original data with missing values (use scatter for NaN visibility)
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(data.index, data['AAPL'], label='AAPL', marker='o', linestyle='--', color='blue')
plt.scatter(data.index, data['MSFT'], label='MSFT', marker='x', color='red')  # Scatter for MSFT to show NaN gaps
plt.title('Original Data with Missing Values')
plt.legend()
plt.xticks(rotation=45)

# Bar chart for correlations (handle NaN)
plt.subplot(1, 2, 2)
tech_labels = list(correlations.keys())
corr_values = [correlations[t] if not np.isnan(correlations[t]) else 0 for t in tech_labels]  # Replace NaN with 0 for plotting
plt.bar(tech_labels, corr_values)
plt.title('Correlation Comparison by Technique')
plt.ylabel('Pearson Correlation')
plt.xticks(rotation=45)
for i, v in enumerate(corr_values):
    plt.text(i, v + 0.01, f'{v:.4f}' if v != 0 else 'NaN', ha='center')

plt.tight_layout()
plt.savefig('correlation_comparison.png')
plt.show()

# Additional plots: Time series after each technique (ensure both series are plotted)
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
axes = axes.flatten()
for i, tech in enumerate(techniques):
    processed_data = apply_technique(data.copy(), tech)
    if not processed_data.empty:
        axes[i].plot(processed_data.index, processed_data['AAPL'], label='AAPL', marker='o', color='blue')
        axes[i].plot(processed_data.index, processed_data['MSFT'], label='MSFT', marker='x', color='red')
    axes[i].set_title(f'{tech.replace("_", " ").title()} - Correlation: {correlations[tech]:.4f}' if not np.isnan(correlations[tech]) else f'{tech.replace("_", " ").title()} - Insufficient Data')
    axes[i].legend()
    axes[i].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('technique_time_series.png')
plt.show()

# Save individual plots for each technique in a new folder
os.makedirs('individual graphs', exist_ok=True)
for tech in techniques:
    processed_data = apply_technique(data.copy(), tech)
    if not processed_data.empty:
        plt.figure(figsize=(10, 6))
        plt.plot(processed_data.index, processed_data['AAPL'], label='AAPL', marker='o', color='blue')
        plt.plot(processed_data.index, processed_data['MSFT'], label='MSFT', marker='x', color='red')
        plt.title(f'{tech.replace("_", " ").title()} - Correlation: {correlations[tech]:.4f}' if not np.isnan(correlations[tech]) else f'{tech.replace("_", " ").title()} - Insufficient Data')
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(f'individual graphs/{tech}_plot.png')
        plt.show()
    else:
        print(f"Skipping plot for {tech}: No data after processing.")
