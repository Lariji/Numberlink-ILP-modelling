import pulp
import time

def getNeighbours(row, column, nRows, nColumns):
    """
    Helper function that gets all the free adjacent cells and return its indexes
    """
    neighbors = list()
    directions = [(-1,0),(1,0),(0,-1),(0,1)]
    for directionRow, directionColumn in directions:
        numberRow, numberColumn = row + directionRow, column + directionColumn
        if 0 <= numberRow < nRows and 0 <= numberColumn < nColumns:
            neighbors.append((numberRow, numberColumn))
    return neighbors

def solveNumberlink_DFJ(grid, nRows, nColumns, endpoints, time_limit=1800):
    """
    Solves Numberlink using a DFJ (Cutting-Plane) approach to eliminate loops.
    To change solver, between cbc and highs, simply go to line 95 and change it
    """
    print("Initiating ILP model (DFJ Formulation)")
    global_start_time = time.perf_counter()
    prob = pulp.LpProblem("solveNumberlink", pulp.LpMinimize)
    flows = list(endpoints.keys())
    dv = {}

    #Initialising Decision Variables
    for row in range(nRows):
        for column in range(nColumns):
            u = (row, column)
            dv[u] = {}
            for cell in getNeighbours(row, column, nRows, nColumns):
                dv[u][cell] = {}
                for k in flows:
                    varName = f"x_{u[0]}_{u[1]}_{cell[0]}_{cell[1]}_flow_{k}"
                    dv[u][cell][k] = pulp.LpVariable(varName, cat=pulp.LpBinary)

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

    print("Starting Cutting-Plane loop for Subtour Elimination (DFJ)")
    
    iteration = 0
    while True:
        iteration += 1
        
        # Checking how much time we have left globally
        elapsed_so_far = time.perf_counter() - global_start_time
        remaining_time = time_limit - elapsed_so_far
        if remaining_time <= 0:
            print(f"Timeout reached at iteration {iteration}!")
            return "Timeout", [], iteration
            
        print(f"Solving Iteration {iteration} (Time left: {round(remaining_time, 1)}s)")
        prob.solve(pulp.HiGHS(msg=0, timeLimit=remaining_time))

        if prob.status == pulp.LpStatusNotSolved:
            return "Timeout", [], iteration
        elif prob.status != pulp.LpStatusOptimal:
            return pulp.LpStatus[prob.status], [], iteration

        # Extracting active edges from the current solution
        active_next_node = {k: {} for k in flows}
        for k in flows:
            for row in range(nRows):
                for column in range(nColumns):
                    u = (row, column)
                    for cell in getNeighbours(row, column, nRows, nColumns):
                        if pulp.value(dv[u][cell][k]) is not None and pulp.value(dv[u][cell][k]) > 0.5:
                            active_next_node[k][u] = cell

        # Detecting disconnected loops
        cycles_found = 0
        for k in flows:
            visited = set()
            for start_node in active_next_node[k].keys():
                if start_node in visited:
                    continue
                current = start_node
                path = []
                while current in active_next_node[k]:
                    if current in path:

                        # hitting a node we already visited
                        loop_start_index = path.index(current)
                        loop_nodes = path[loop_start_index:]

                        # Add the subtour elimination constraint to the ILP
                        loop_edges = []
                        for i in range(len(loop_nodes)):
                            u = loop_nodes[i]
                            v = loop_nodes[(i+1) % len(loop_nodes)]
                            loop_edges.append(dv[u][v][k])
                        constraint_name = f"SEC_iter{iteration}_flow{k}_{current[0]}_{current[1]}"
                        prob += (pulp.lpSum(loop_edges) <= len(loop_nodes) - 1, constraint_name)
                        cycles_found += 1
                        visited.update(loop_nodes)
                        break           

                    path.append(current)
                    visited.add(current)
                    current = active_next_node[k][current]

        # If no cycles were found, we have an optimal solution
        if cycles_found == 0:
            print(f"Optimal solution found without loops after {iteration} iterations.")
            break
        else:
            print(f"Found {cycles_found} illegal loops. Adding constraints and resolving.")
    
    paths = []
    for k in flows:
        for u, v in active_next_node[k].items():
            paths.append((u, v, k))
            
    paths.sort(key=lambda item: item[2])
    return pulp.LpStatus[prob.status], paths, iteration