import os
from src.parser import puzzle_parser
from src.solvers.solver import solveNumberlink_DFJ
from src.visualiser import printSolvedGrid

def main():
    """
    Function to call helper functions, solve and print singular puzzles
    If want to run on DFJ, simply add iterations variable after active arc in line 18
    """
    puzzle_file = os.path.join("puzzles", "puzzle_25.txt")
    print(f"Loading {puzzle_file}\n")
    
    # Parsing and solving it
    grid, n_rows, n_cols, terminals = puzzle_parser(puzzle_file)
    if grid is None:
        return
    status, active_arcs,iteration  = solveNumberlink_DFJ(grid, n_rows, n_cols, terminals,1800)
    
    # Printing results
    print(f"\nFinal Status: {status}")
    if status == "Optimal":
        printSolvedGrid(n_rows,n_cols,active_arcs)
    else:
        print("The solver could not find a valid solution")

if __name__ == "__main__":
    main()