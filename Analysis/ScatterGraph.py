import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr

# loading all files
all_files = [
    'results/benchmark_dfj_resultsCBC.csv',
    'results/benchmark_resultsCommodityCBC.csv',
    'results/benchmark_resultsMTZCBC.csv',
    'results/benchmark_dfj_resultsHIGHS.csv',
    'results/benchmark_resultsCommodityHIGHS.csv',
    'results/benchmark_resultsMTZHIGHS.csv'
]
density_column = 'Number of Pairs'
dataframes = []
for file in all_files:
    df = pd.read_csv(file)[['Grid Size', 'Status', 'Time Taken (Seconds)', density_column]]
    dataframes.append(df)
combined_df = pd.concat(dataframes, ignore_index=True)

# Filter for 10x10 and 11x11, optimal only
valid_data = combined_df[
    (combined_df['Grid Size'].isin(['10x10', '11x11'])) & 
    (combined_df['Status'] == 'Optimal')
].copy()

# Calculate individual correlations
data_10 = valid_data[valid_data['Grid Size'] == '10x10']
data_11 = valid_data[valid_data['Grid Size'] == '11x11']
corr_10, _ = pearsonr(data_10[density_column], data_10['Time Taken (Seconds)'])
corr_11, _ = pearsonr(data_11[density_column], data_11['Time Taken (Seconds)'])

# Plotting
sns.set_theme(style="whitegrid")

g = sns.lmplot(
    data=valid_data, 
    x=density_column, 
    y='Time Taken (Seconds)', 
    hue='Grid Size', 
    palette=['blue', 'orange'],
    scatter_kws={'alpha': 0.5, 's': 40}, 
    line_kws={'linewidth': 3}, 
    height=6, 
    aspect=1.5,
    legend=True
)

# Custom title showing both correlations
title_text = (f'Pair Density vs Time (All Formulations)\n'
              f'10x10 Correlation (r): {corr_10:.2f} | 11x11 Correlation (r): {corr_11:.2f}')
plt.title(title_text, fontsize=14, fontweight='bold', pad=15)
plt.xlabel(f'{density_column}', fontsize=12)
plt.ylabel('Time Taken (Seconds)', fontsize=12)
plt.tight_layout()
plt.show()