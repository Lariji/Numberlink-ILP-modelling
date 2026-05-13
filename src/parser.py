def puzzle_parser(filePath):
    """
    Reads a text file for a puzzle
    """
    # Creating the variables and opening the file
    grid = []
    endPoints = {}

    with open(filePath,"r") as f:
        # Reading the first line for the dimension of the grid
        lines = f.readlines()
        firstLine = lines[0].strip().split()
        rows = int(firstLine[0])
        cols = int(firstLine[1])

        for row, line in enumerate(lines[1:]):
          parsedRow = []
          rowValues = line.strip().split()
          # Building the 2d grid
          for column, value in enumerate(rowValues):
             # Some puzzles use . instead of 0
             if value == ".":
                num = 0
             else:
                num = int(value)
             
             parsedRow.append(num)
            # adding the endpoints to the dictionary
             if num != 0:
                if num not in endPoints:
                   endPoints[num] = [] 
                endPoints[num].append((row,column))        
          grid.append(parsedRow)

    # Validating the grid dimensions and the endpoints
    if len(grid) != rows or len(grid[0]) != cols:
       raise ValueError("Grid dimensions do not match expected numbers")
    for num, coords in endPoints.items():
       if len(coords) != 2:
          raise ValueError(f"Exact 2 endpoints needed. There are currently {len(coords)} endpoints for {num}")
    return grid,rows,cols,endPoints