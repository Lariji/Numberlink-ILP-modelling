import pandas as pd
from functools import reduce


files_solver_1 = [
    'results/benchmark_dfj_resultsCBC.csv',
    'results/benchmark_resultsCommodityCBC.csv',
    'results/benchmark_resultsMTZCBC.csv'
]
files_solver_2 = [
    'results/benchmark_dfj_resultsHighs.csv',       # <-- REPLACE THESE
    'results/benchmark_resultsCommodityHighs.csv',  # <-- REPLACE THESE
    'results/benchmark_resultsMTZHighs.csv'         # <-- REPLACE THESE
]

all_files = files_solver_1 + files_solver_2


dataframes = []
for i, file_path in enumerate(all_files):
    df = pd.read_csv(file_path)
    df = df[['Puzzle Name', 'Status', 'Time Taken (Seconds)']].copy()
    df.rename(columns={
        'Status': f'Status_{i}',
        'Time Taken (Seconds)': f'Time_{i}'
    }, inplace=True)
    dataframes.append(df)

# Merging and enforcing optimals only rule
merged_df = reduce(lambda left, right: pd.merge(left, right, on='Puzzle Name'), dataframes)
optimal_puzzles = merged_df[
    (merged_df['Status_0'] == 'Optimal') & 
    (merged_df['Status_1'] == 'Optimal') & 
    (merged_df['Status_2'] == 'Optimal') & 
    (merged_df['Status_3'] == 'Optimal') & 
    (merged_df['Status_4'] == 'Optimal') & 
    (merged_df['Status_5'] == 'Optimal')
]

time_cols_solver_1 = ['Time_0', 'Time_1', 'Time_2']
time_cols_solver_2 = ['Time_3', 'Time_4', 'Time_5']

avg_time_solver_1 = optimal_puzzles[time_cols_solver_1].mean().mean()
avg_time_solver_2 = optimal_puzzles[time_cols_solver_2].mean().mean()

print(f"Total puzzles optimal across ALL 6 files: {len(optimal_puzzles)}")
print(f"Average solving time for Solver 1 (CBC): {avg_time_solver_1:.2f} seconds")
print(f"Average solving time for Solver 2 (Highs): {avg_time_solver_2:.2f} seconds")