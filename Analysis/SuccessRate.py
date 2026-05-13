import pandas as pd

files_to_check = {
    "DFJ CBC": 'results/benchmark_dfj_resultsCBC.csv',
    "Commodity CBC": 'results/benchmark_resultsCommodityCBC.csv',
    "MTZ CBC": 'results/benchmark_resultsMTZCBC.csv',
    "DFJ HIGHS": 'results/benchmark_dfj_resultsHIGHS.csv',       
    "Commodity HIGHS": 'results/benchmark_resultsCommodityHIGHS.csv',  
    "MTZ HIGHS": 'results/benchmark_resultsMTZHIGHS.csv'        
}

print("Success Rates by Solver and Formulation:")
print("-" * 50)

# Loop through each file, calculate the percentage, and print it
for name, file_path in files_to_check.items():
    df = pd.read_csv(file_path)
    total_puzzles = len(df)
    optimal_count = len(df[df['Status'] == 'Optimal'])
    success_rate = (optimal_count / total_puzzles) * 100
    
    print(f"{name}:\t{success_rate:.2f}%  ({optimal_count}/{total_puzzles} solved)")