import pandas as pd

all_files = [
    'results/benchmark_dfj_resultsCBC.csv',
    'results/benchmark_resultsCommodityCBC.csv',
    'results/benchmark_resultsMTZCBC.csv',
    'results/benchmark_dfj_resultsHighs.csv',       
    'results/benchmark_resultsCommodityHighs.csv',  
    'results/benchmark_resultsMTZHighs.csv'         
]

dataframes = []
for file_path in all_files:
    df = pd.read_csv(file_path)
    # Keep only the columns we need for this specific task
    df = df[['Grid Size', 'Status', 'Time Taken (Seconds)']]
    dataframes.append(df)
combined_df = pd.concat(dataframes, ignore_index=True)

#Filtering timeouts
valid_data = combined_df[combined_df['Status'] != 'Timeout']

# This automatically calculates the average for 5x5, 7x7, etc.
average_by_grid = valid_data.groupby('Grid Size')['Time Taken (Seconds)'].mean().reset_index()

print("Average Solving Time by Grid Size (Excluding Timeouts):")
print("-" * 55)
for index, row in average_by_grid.iterrows():
    print(f"Grid Size {row['Grid Size']}:\t{row['Time Taken (Seconds)']:.2f} seconds")