def printSolvedGrid(nRows,nColumns,activeArcs):
    """
    Takes the coordinates from the solver and prints a 2D grid showing the solution
    """
    # Creating the blank grid
    grid = [["." for _ in range(nColumns)]for _ in range(nRows)]

    for u,cell,k in activeArcs:
        # Getting the next movement and writing the flow in it
        r1,c1 = u
        r2,c2 = cell
        grid[r1][c1] = str(k)
        grid[r2][c2] = str(k)

    print("\n"+ "="*30)
    print("Solved numberlink")
    print("="*30)

    for row in grid:
        print(" "+ " ".join(row))

    print("="*30+"\n")
