import os
import glob
import time
import csv
from src.parser import puzzle_parser
from src.solvers.solver import solveNumberlink_DFJ
from src.visualiser import printSolvedGrid

def main():
    """
    Function to fetch all puzzles from the folder, run one at a time
    and save important information such as time taken and number of pairs
    and add it to a csv file.
    It can use only dfj, given the algorithm's nature
    """
    puzzle_dir = "puzzles"
    output_file = "benchmark_dfj_results.csv"
    max_solve_time = 1800 
    file_pattern = os.path.join(puzzle_dir, "puzzle_*.txt")
    puzzle_files = glob.glob(file_pattern)
    
    # Sorting the files in order
    puzzle_files.sort(key=lambda x: int(os.path.basename(x).replace('puzzle_', '').replace('.txt', '')) if os.path.basename(x).replace('puzzle_', '').replace('.txt', '').isdigit() else x)
    print(f"Found {len(puzzle_files)} puzzles. Starting DFJ batch benchmark")
    print(f"Time limit per puzzle set to: {max_solve_time} seconds\n")

    with open(output_file, mode='w', newline='') as csv_file:
        writer = csv.writer(csv_file)
        # Headers for the CSV file
        writer.writerow(["Puzzle Name", "Grid Size", "Rows", "Cols", "Number of Pairs", "Status", "Iterations", "Time Taken (Seconds)"])

        for puzzle_file in puzzle_files:
            filename = os.path.basename(puzzle_file)
            print(f"\nRunning {filename}")
            
            grid, n_rows, n_cols, terminals = puzzle_parser(puzzle_file)
            if grid is None:
                print(f"Failed to parse {filename}")
                continue
                
            grid_size = f"{n_rows}x{n_cols}"
            num_pairs = len(terminals) 
            start_time = time.perf_counter()
            
            # Pass the time limit and capture the iteration count from the DFJ solver
            status, active_arcs, total_iterations = solveNumberlink_DFJ(grid, n_rows, n_cols, terminals, time_limit=max_solve_time)
            end_time = time.perf_counter()
            time_taken = round(end_time - start_time, 4)
            
            # If the script took the max time, enforce the "Timeout" label
            if time_taken >= (max_solve_time - 2):
                status = "Timeout"
            writer.writerow([filename, grid_size, n_rows, n_cols, num_pairs, status, total_iterations, time_taken])
            
            print(f"  -> Status: {status}  Iterations: {total_iterations}  Total Time: {time_taken}s")

    print(f"\nBenchmark complete. All results saved to '{output_file}'.")

if __name__ == "__main__":
    main()