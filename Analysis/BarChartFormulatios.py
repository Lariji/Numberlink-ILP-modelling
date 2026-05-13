import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from functools import reduce


files_cbc = {
    'DFJ': 'results/benchmark_dfj_resultsCBC.csv',
    'Commodity': 'results/benchmark_resultsCommodityCBC.csv',
    'MTZ': 'results/benchmark_resultsMTZCBC.csv'
}
files_highs = {
    'DFJ': 'results/benchmark_dfj_resultsHIGHS.csv',
    'Commodity': 'results/benchmark_resultsCommodityHIGHS.csv',
    'MTZ': 'results/benchmark_resultsMTZHIGHS.csv'
}

# Fetching success percentage
success_data = []
for solver_name, solver_files in [('CBC', files_cbc), ('HIGHS', files_highs)]:
    for form_name, path in solver_files.items():
        df = pd.read_csv(path)
        rate = (len(df[df['Status'] == 'Optimal']) / len(df)) * 100

        success_data.append({
            'Formulation': form_name,
            'Solver': solver_name,
            'Success Rate (%)': rate
        })

success_df = pd.DataFrame(success_data)

# Fetching average time
time_data = []

for solver_name, solver_files in [('CBC', files_cbc), ('HIGHS', files_highs)]:

    dfs = []
    for form_name, path in solver_files.items():
        df = pd.read_csv(path)[['Puzzle Name', 'Status', 'Time Taken (Seconds)']]

        # Rename columns for merging
        df.rename(columns={
            'Status': f'Status_{form_name}',
            'Time Taken (Seconds)': f'Time_{form_name}'
        }, inplace=True)

        dfs.append(df)
    merged = reduce(lambda l, r: pd.merge(l, r, on='Puzzle Name'), dfs)

    # Keep only puzzles solved optimally by all formulations
    optimal_only = merged[
        (merged['Status_DFJ'] == 'Optimal') &
        (merged['Status_Commodity'] == 'Optimal') &
        (merged['Status_MTZ'] == 'Optimal')
    ]

    # Compute average times
    for form_name in ['DFJ', 'Commodity', 'MTZ']:
        avg_time = optimal_only[f'Time_{form_name}'].mean()

        time_data.append({
            'Formulation': form_name,
            'Solver': solver_name,
            'Average Time (s)': avg_time
        })

time_df = pd.DataFrame(time_data)

# ploting the graphs
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

#Sucess rate bar
sns.barplot(
    data=success_df,
    x='Formulation',
    y='Success Rate (%)',
    hue='Solver',
    ax=axes[0],
    palette='Set1'
)
axes[0].set_title(
    'Success Rate by Formulation and Solver',
    fontsize=14,
    fontweight='bold'
)
axes[0].set_ylim(0, 105)

# Add percentage labels above bars 
for p in axes[0].patches:
    if p.get_height() > 0:
        axes[0].annotate(
            f"{p.get_height():.1f}%",
            (p.get_x() + p.get_width() / 2., p.get_height()),
            ha='center',
            va='center',
            fontsize=10,
            color='black',
            xytext=(0, 5),
            textcoords='offset points'
        )

#Average time bar
sns.barplot(
    data=time_df,
    x='Formulation',
    y='Average Time (s)',
    hue='Solver',
    ax=axes[1],
    palette='Set1'
)

axes[1].set_title(
    'Average Solve Time(All optimal)',
    fontsize=14,
    fontweight='bold'
)

# Add time labels above bars 
for p in axes[1].patches:
    if p.get_height() > 0:
        axes[1].annotate(
            f"{p.get_height():.2f}s",
            (p.get_x() + p.get_width() / 2., p.get_height()),
            ha='center',
            va='center',
            fontsize=10,
            color='black',
            xytext=(0, 5),
            textcoords='offset points'
        )
        
plt.tight_layout()
plt.show()