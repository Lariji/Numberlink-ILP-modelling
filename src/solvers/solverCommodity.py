import pulp

def getNeighbours(row,column,nRows,nColumns):
    """
    Helper function that gets all the free adjacent cells and return its indexes
    """
    neighbors = list()
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    for directionRow,directionColumn in directions:
        numberRow,numberColumn = row + directionRow, column+directionColumn
        if 0 <= numberRow <nRows and 0 <=numberColumn < nColumns:
            neighbors.append((numberRow,numberColumn))
    return neighbors

def solveNumberlink(grid,nRows,nColumns,endpoints,time_limit):
    """
    Solves Numberlink using a Single-Commodity Flow approach to eliminate loops.
    To change solver, between cbc and highs, simply go to line 95 and change it
    """
    print("Initiating ILP model (Commodity Flow)")
    prob = pulp.LpProblem("solveNumberlink", pulp.LpMinimize)
    flows = list(endpoints.keys())
    
    # dv stores wether a path has been taken, fv stores the integer water amount (How much water is in the pipe?)
    dv = {}
    fv = {}
    totalCells = nRows * nColumns

    # Initialising Decision Variables
    for row in range(nRows):
        for column in range(nColumns):
            u = (row,column)
            dv[u] = {}
            fv[u] = {}
            for cell in getNeighbours(row,column,nRows,nColumns):
                dv[u][cell] = {}
                fv[u][cell] = {}
                for k in flows:
                    dv[u][cell][k] = pulp.LpVariable(f"x_{u}_{cell}_flow_{k}", cat=pulp.LpBinary)
                    fv[u][cell][k] = pulp.LpVariable(f"f_{u}_{cell}_flow_{k}", lowBound=0, upBound=totalCells, cat=pulp.LpInteger)

    print("Adding Standard Flow Conservation and Coverage")
    # Adding the rule of flow conversation
    allEndpoints = [cell for cells in endpoints.values() for cell in cells]
    for k in flows:
        source = endpoints[k][0]
        sink = endpoints[k][1]
        for row in range(nRows):
            for column in range(nColumns):
                u = (row,column)
                
                # Binary flow conservation
                if u == source: rhs = 1
                elif u == sink: rhs = -1
                else: rhs = 0
                outgoing = pulp.lpSum([dv[u][cell][k] for cell in getNeighbours(row,column,nRows,nColumns)])
                incoming = pulp.lpSum([dv[cell][u][k] for cell in getNeighbours(row,column,nRows,nColumns)])  
                prob += (outgoing - incoming == rhs, f"route_conservation_{u}_flow_{k}")

                # Full grid coverage
                incidentEdges = pulp.lpSum([dv[u][cell][k] + dv[cell][u][k] for cell in getNeighbours(row,column,nRows,nColumns) for k in flows])
                if u in allEndpoints:
                    prob += (incidentEdges == 1, f"cell_Terminal_{u}_{k}")
                else:
                    prob += (incidentEdges == 2, f"cell_empty_{u}_{k}")

    print("Adding Commodity Flow")
    # Commodity flow logic
    for k in flows:
        source = endpoints[k][0]
        sink = endpoints[k][1]
        for row in range(nRows):
            for column in range(nColumns):
                u = (row,column)
                
                # Water can only flow if pipe is open
                for cell in getNeighbours(row,column,nRows,nColumns):
                    prob += (fv[u][cell][k] <= totalCells * dv[u][cell][k], f"Capacity_{u}_{cell}_flow_{k}")

                # If its not sink or source, it drinks one then gives one
                if u != source and u != sink:
                    water_in = pulp.lpSum([fv[cell][u][k] for cell in getNeighbours(row,column,nRows,nColumns)])
                    water_out = pulp.lpSum([fv[u][cell][k] for cell in getNeighbours(row,column,nRows,nColumns)])
                    pipe_in = pulp.lpSum([dv[cell][u][k] for cell in getNeighbours(row,column,nRows,nColumns)])
    
                    prob += (water_in - water_out == pipe_in, f"Consumption_{u}_flow_{k}")

    print("Solving now")
    prob.solve(pulp.HiGHS(msg=0,timeLimit=time_limit))
    statusString = pulp.LpStatus[prob.status]
    paths = []
    
    if prob.status == pulp.LpStatusOptimal:
        for row in range(nRows):
            for column in range(nColumns):
                u = (row,column)
                for cell in getNeighbours(row,column,nRows,nColumns):
                    for k in flows:
                        if pulp.value(dv[u][cell][k]) is not None and pulp.value(dv[u][cell][k]) > 0.5:
                            paths.append((u,cell,k))
        paths.sort(key=lambda item: item[2])                        
    elif prob.status == pulp.LpStatusNotSolved:
        statusString = "Timeout"
    return statusString, paths