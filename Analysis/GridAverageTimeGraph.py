import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Loading and combining files
all_files = [
    'results/benchmark_dfj_resultsCBC.csv',
    'results/benchmark_resultsCommodityCBC.csv',
    'results/benchmark_resultsMTZCBC.csv',
    'results/benchmark_dfj_resultsHIGHS.csv',
    'results/benchmark_resultsCommodityHIGHS.csv',
    'results/benchmark_resultsMTZHIGHS.csv'
]
dataframes = []
for file_path in all_files:
    df = pd.read_csv(file_path)[['Grid Size', 'Status', 'Time Taken (Seconds)']]
    dataframes.append(df)
combined_df = pd.concat(dataframes, ignore_index=True)


# Filtering out timeouts,and 14x14 and normalise
valid_data = combined_df[combined_df['Status'] == 'Optimal'].copy()
valid_data['Grid N'] = valid_data['Grid Size'].apply(lambda x: int(x.split('x')[0]))
valid_data = valid_data[valid_data['Grid N'] != 14]

# Calculating average time per grid size
avg_data = valid_data.groupby('Grid N')['Time Taken (Seconds)'].mean().reset_index()

#Plotting the Graphs
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Graph A: Linear Scale
sns.lineplot(
    data=avg_data,
    x='Grid N',
    y='Time Taken (Seconds)',
    marker='o',
    ax=axes[0],
    color='blue',
    linewidth=2
)
axes[0].set_title('Average Solve Time vs. Grid Size (Linear Scale)', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Grid Size (N x N)', fontsize=12)
axes[0].set_ylabel('Time (Seconds)', fontsize=12)
axes[0].set_xticks(avg_data['Grid N'].unique())

# Graph B: Log Scale
sns.lineplot(
    data=avg_data,
    x='Grid N',
    y='Time Taken (Seconds)',
    marker='o',
    ax=axes[1],
    color='red',
    linewidth=2
)
axes[1].set_yscale('log')
axes[1].set_title('Average Solve Time vs. Grid Size (Log Scale)', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Grid Size (N x N)', fontsize=12)
axes[1].set_ylabel('Time (Seconds) - Logarithmic', fontsize=12)
axes[1].set_xticks(avg_data['Grid N'].unique())

# Final layout
plt.tight_layout()
plt.show()