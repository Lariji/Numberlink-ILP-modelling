import pandas as pd

file_path = 'results/benchmark_resultsMTZCBC.csv'
df = pd.read_csv(file_path)[['Puzzle Name', 'Status', 'Time Taken (Seconds)']].copy()

# Keep only optimal solutions
optimal_df = df[df['Status'] == 'Optimal']
avg_time = optimal_df['Time Taken (Seconds)'].mean()

print(f"File: {file_path}")
print(f"Number of optimal puzzles: {len(optimal_df)}")
print(f"Average time: {avg_time:.2f} seconds")