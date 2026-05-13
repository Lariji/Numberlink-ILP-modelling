import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import pearsonr

# Uploading a single file
single_file_path = 'results/benchmark_resultsMTZCBC.csv' 
density_column = 'Number of Pairs' 
df = pd.read_csv(single_file_path)[['Grid Size', 'Status', 'Time Taken (Seconds)', density_column]]

# Filter for 10x10 and 11x11, Optimal only
valid_data = df[
    (df['Grid Size'].isin(['10x10', '11x11'])) & 
    (df['Status'] == 'Optimal')
].copy()

# Calculate individual correlations
data_10 = valid_data[valid_data['Grid Size'] == '10x10']
data_11 = valid_data[valid_data['Grid Size'] == '11x11']
corr_10, _ = pearsonr(data_10[density_column], data_10['Time Taken (Seconds)'])
corr_11, _ = pearsonr(data_11[density_column], data_11['Time Taken (Seconds)'])

#Plotting
sns.set_theme(style="whitegrid")

# getting the name of the file for the title
file_name_display = single_file_path.split('/')[-1].replace('.csv', '')
g = sns.lmplot(
    data=valid_data, 
    x=density_column, 
    y='Time Taken (Seconds)', 
    hue='Grid Size', 
    palette=['blue', 'orange'],
    scatter_kws={'alpha': 0.6, 's': 50}, 
    line_kws={'linewidth': 3}, 
    height=6, 
    aspect=1.5,
    legend=True
)

title_text = (f'Number of pairs vs Time ({file_name_display})\n'
              f'10x10 Correlation (r): {corr_10:.2f} | 11x11 Correlation (r): {corr_11:.2f}')
plt.title(title_text, fontsize=14, fontweight='bold', pad=15)
plt.xlabel(f'{density_column}', fontsize=12)
plt.ylabel('Time Taken (Seconds)', fontsize=12)
plt.tight_layout()
plt.show()