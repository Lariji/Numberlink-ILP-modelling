import pandas as pd
from functools import reduce

# Loading and merging files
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
    df.rename(columns={
        'Status': f'Status_{i}',
        'Time Taken (Seconds)': f'Time_{i}'
    }, inplace=True)
    dataframes.append(df)

merged_df = reduce(lambda left, right: pd.merge(left, right, on='Puzzle Name'), dataframes)

# Compute average time, but no constraint that all formulations have to be optimal
dfj_optimal = merged_df[
    (merged_df['Status_0'] == 'Optimal') &
    (merged_df['Status_3'] == 'Optimal')
]
avg_dfj = dfj_optimal[['Time_0', 'Time_3']].mean().mean()
commodity_optimal = merged_df[
    (merged_df['Status_1'] == 'Optimal') &
    (merged_df['Status_4'] == 'Optimal')
]
avg_commodity = commodity_optimal[['Time_1', 'Time_4']].mean().mean()
mtz_optimal = merged_df[
    (merged_df['Status_2'] == 'Optimal') &
    (merged_df['Status_5'] == 'Optimal')
]
avg_mtz = mtz_optimal[['Time_2', 'Time_5']].mean().mean()


print(f"DFJ optimal puzzles: {len(dfj_optimal)}")
print(f"Commodity optimal puzzles: {len(commodity_optimal)}")
print(f"MTZ optimal puzzles: {len(mtz_optimal)}")
print("-" * 55)
print(f"Average Time for DFJ Formulation: {avg_dfj:.2f} seconds")
print(f"Average Time for Commodity Formulation: {avg_commodity:.2f} seconds")
print(f"Average Time for MTZ Formulation: {avg_mtz:.2f} seconds")