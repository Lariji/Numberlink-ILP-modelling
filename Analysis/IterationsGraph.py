import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Merging the files into one
iteration_column = 'Iterations' 
df_cbc = pd.read_csv('results/benchmark_dfj_resultsCBC.csv')
df_cbc['Solver'] = 'CBC'
df_highs = pd.read_csv('results/benchmark_dfj_resultsHIGHS.csv')
df_highs['Solver'] = 'HIGHS'
dfj_data = pd.concat([df_cbc, df_highs], ignore_index=True)

#normalising the data
dfj_data['Grid N'] = dfj_data['Grid Size'].apply(lambda x: int(x.split('x')[0]))
optimal_dfj = dfj_data[dfj_data['Status'] == 'Optimal']
timeout_dfj = dfj_data[dfj_data['Status'] == 'Timeout']

avg_optimal = optimal_dfj.groupby(['Grid N', 'Solver'])[iteration_column].mean().reset_index()
#Plotting
sns.set_theme(style="whitegrid", rc={"axes.spines.right": False, "axes.spines.top": False})
fig, ax = plt.subplots(figsize=(10, 6))
sns.lineplot(
    data=avg_optimal, x='Grid N', y=iteration_column, hue='Solver', 
    marker='o', markersize=8, linewidth=2.5, palette='Set1', ax=ax
)

# Overlaying the Timeouts as floating "X" marks
sns.scatterplot(
    data=timeout_dfj, x='Grid N', y=iteration_column, hue='Solver',
    marker='X', s=100, alpha=0.6, palette='Set1', legend=False, ax=ax
)

plt.title('DFJ Iterations vs. Grid Size (Timeouts shown as X)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Grid Size (N x N)', fontsize=12)
plt.ylabel('Iterations', fontsize=12)
plt.xticks(sorted(dfj_data['Grid N'].unique()))
plt.tight_layout()
plt.show()