import pulp

def getNeighbours(row, column, nRows, nColumns):
    """
    Helper function that gets all the free adjacent cells and return its indexes
    """
    neighbors = list()
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for directionRow, directionColumn in directions:
        numberRow, numberColumn = row + directionRow, column + directionColumn
        if 0 <= numberRow < nRows and 0 <= numberColumn < nColumns:
            neighbors.append((numberRow, numberColumn))
    return neighbors

def solveNumberlink(grid, nRows, nColumns, endpoints, time_limit):
    """
    Solves Numberlink using the Miller-Tucker-Zemlin (MTZ) approach to eliminate loops.
    """
    print("Initiating ILP model (MTZ)")
    prob = pulp.LpProblem("solveNumberlink", pulp.LpMinimize)
    flows = list(endpoints.keys())
    
    # dv stores wether a path has been taken, rank stores the MTZ step value 
    dv = {}
    rank = {}
    totalCells = nRows * nColumns

    #Initialising decision variables
    for row in range(nRows):
        for column in range(nColumns):
            u = (row, column)
            dv[u] = {}
            rank[u] = {}
            
            # Rank variable for each cell and each flow
            for k in flows:
                rank[u][k] = pulp.LpVariable(f"rank_{u}_flow_{k}", lowBound=1, upBound=totalCells, cat=pulp.LpInteger)
                
            for cell in getNeighbours(row, column, nRows, nColumns):
                dv[u][cell] = {}
                for k in flows:
                    # Binary routing variable
                    dv[u][cell][k] = pulp.LpVariable(f"x_{u}_{cell}_flow_{k}", cat=pulp.LpBinary)

    print("Adding Standard Flow Conservation and Coverage")
    # Adding the rule of flow conversation
    allEndpoints = [cell for cells in endpoints.values() for cell in cells]
    for k in flows:
        source = endpoints[k][0]
        sink = endpoints[k][1]
        for row in range(nRows):
            for column in range(nColumns):
                u = (row, column)
                
                # Binary flow conservation
                if u == source: rhs = 1
                elif u == sink: rhs = -1
                else: rhs = 0
                outgoing = pulp.lpSum([dv[u][cell][k] for cell in getNeighbours(row, column, nRows, nColumns)])
                incoming = pulp.lpSum([dv[cell][u][k] for cell in getNeighbours(row, column, nRows, nColumns)])  
                prob += (outgoing - incoming == rhs, f"route_conservation_{u}_flow_{k}")

                # Full grid coverage rule, making sure every cell has something going in and out, unless its terminal
                incidentEdges = pulp.lpSum([dv[u][cell][k] + dv[cell][u][k] for cell in getNeighbours(row, column, nRows, nColumns) for k in flows])
                if u in allEndpoints:
                    prob += (incidentEdges == 1, f"cell_Terminal_{u}_{k}")
                else:
                    prob += (incidentEdges == 2, f"cell_empty_{u}_{k}")

    print("Adding MTZ Constraints (Loop Elimination)")
    # MTZ subtour elimination logic
    for k in flows:
        for row in range(nRows):
            for column in range(nColumns):
                u = (row, column)
                for cell in getNeighbours(row, column, nRows, nColumns):
                    # MTZ constraint: If dv == 1, rank[cell] >= rank[u] + 1
                    prob += (
                        rank[u][k] - rank[cell][k] + 1 <= totalCells * (1 - dv[u][cell][k]),
                        f"MTZ_{u}_{cell}_flow_{k}"
                    )

    print("Solving now")
    prob.solve(pulp.PULP_CBC_CMD(msg=0, timeLimit=time_limit))
    statusString = pulp.LpStatus[prob.status]
    paths = []
    
    if prob.status == pulp.LpStatusOptimal:
        for row in range(nRows):
            for column in range(nColumns):
                u = (row, column)
                for cell in getNeighbours(row, column, nRows, nColumns):
                    for k in flows:
                        if pulp.value(dv[u][cell][k]) is not None and pulp.value(dv[u][cell][k]) > 0.5:
                            paths.append((u, cell, k))
        paths.sort(key=lambda item: item[2])                        
    elif prob.status == pulp.LpStatusNotSolved:
        statusString = "Timeout"
        
    return statusString, paths