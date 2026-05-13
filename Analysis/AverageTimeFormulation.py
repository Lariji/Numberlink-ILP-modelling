import pandas as pd
from functools import reduce

#loading and merging files
files_cbc = [
    'results/benchmark_dfj_resultsCBC.csv',      
    'results/benchmark_resultsCommodityCBC.csv',  
    'results/benchmark_resultsMTZCBC.csv'         
]
files_highs = [
    'results/benchmark_dfj_resultsHIGHS.csv',       
    'results/benchmark_resultsCommodityHIGHS.csv',  
    'results/benchmark_resultsMTZHIGHS.csv'        
]
all_files = files_cbc + files_highs

dataframes = []
for i, file_path in enumerate(all_files):
    df = pd.read_csv(file_path)[['Puzzle Name', 'Status', 'Time Taken (Seconds)']].copy()
    df.rename(columns={'Status': f'Status_{i}', 'Time Taken (Seconds)': f'Time_{i}'}, inplace=True)
    dataframes.append(df)

merged_df = reduce(lambda left, right: pd.merge(left, right, on='Puzzle Name'), dataframes)


optimal_puzzles = merged_df[
    (merged_df['Status_0'] == 'Optimal') & (merged_df['Status_1'] == 'Optimal') & 
    (merged_df['Status_2'] == 'Optimal') & (merged_df['Status_3'] == 'Optimal') & 
    (merged_df['Status_4'] == 'Optimal') & (merged_df['Status_5'] == 'Optimal')
]

#The "magic numbers" are the order we upload the files to the code
avg_dfj = optimal_puzzles[['Time_0', 'Time_3']].mean().mean()
avg_commodity = optimal_puzzles[['Time_1', 'Time_4']].mean().mean()
avg_mtz = optimal_puzzles[['Time_2', 'Time_5']].mean().mean()

print(f"Total optimal puzzles across all 6 configurations: {len(optimal_puzzles)}")
print("-" * 55)
print(f"Average Time for DFJ Formulation: {avg_dfj:.2f} seconds")
print(f"Average Time for Commodity Formulation: {avg_commodity:.2f} seconds")
print(f"Average Time for MTZ Formulation: {avg_mtz:.2f} seconds")