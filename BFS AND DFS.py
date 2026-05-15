# Step 1 - Create Graph using Dictionary

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}


# Step 2 - DFS Function

visited = set()   # Stores visited nodes

def dfs(node):

    # Check node not visited
    if node not in visited:

        print(node)

        visited.add(node)

        # Visit all neighbouring nodes
        for neighbour in graph[node]:

            dfs(neighbour)


# Step 3 - Call DFS Function

print("Depth First Search")

dfs('A')


# Step 4 - BFS Function

visited = []   # Stores visited nodes

queue = []     # Queue used for BFS


def bfs(node):

    visited.append(node)

    queue.append(node)

    while queue:

        # Remove first element from queue
        s = queue.pop(0)

        print(s)

        # Visit neighbouring nodes
        for neighbour in graph[s]:

            if neighbour not in visited:

                visited.append(neighbour)

                queue.append(neighbour)


# Step 5 - Call BFS Function

print("Breadth First Search")

bfs('A')