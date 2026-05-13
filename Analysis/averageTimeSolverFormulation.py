import pandas as pd

#Uploading the files and merging them
df1 = pd.read_csv('results/benchmark_dfj_resultsHighs.csv')
df2 = pd.read_csv('results/benchmark_resultsCommodityHighs.csv')
df3 = pd.read_csv('results/benchmark_resultsMTZHighs.csv')
merged_df = df1.merge(df2, on='Puzzle Name', suffixes=('_1', '_2'))#renaming columns of file 1 and 2
merged_df = merged_df.merge(df3, on='Puzzle Name')

# Renaming the columns from the third file for clarity
merged_df.rename(columns={'Time Taken (Seconds)': 'Time Taken (Seconds)_3', 'Status': 'Status_3'}, inplace=True)

#Optimal only
optimal_puzzles = merged_df[
    (merged_df['Status_1'] == 'Optimal') & 
    (merged_df['Status_2'] == 'Optimal') & 
    (merged_df['Status_3'] == 'Optimal')
]

avg_time_file1 = optimal_puzzles['Time Taken (Seconds)_1'].mean()
avg_time_file2 = optimal_puzzles['Time Taken (Seconds)_2'].mean()
avg_time_file3 = optimal_puzzles['Time Taken (Seconds)_3'].mean()

print(f"Total optimal puzzles found: {len(optimal_puzzles)}")
print(f"Average time for DFJ (File 1): {avg_time_file1:.2f} seconds")
print(f"Average time for Commodity (File 2): {avg_time_file2:.2f} seconds")
print(f"Average time for MTZ (File 3): {avg_time_file3:.2f} seconds")