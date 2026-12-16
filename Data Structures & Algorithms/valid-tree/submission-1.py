'''
hints:
- |E| = |V| - 1. -> use edge count check
- must be connected graph - all verticies are reachable -> DFS
- no cycle
Approach A: # Edge count check + DFS(check if all edge connected )

'''

"""
building an adjacency list of a graph"
Original (undirected, numbered, no weights):

adj = [[] for _ in range(n)]
for a, b in edges:
    adj[a].append(b)
    adj[b].append(a)

1. Directed: one-way edges, so drop the reverse line.

for a, b in edges:
    adj[a].append(b)

2. Named nodes: use a dictionary that auto-creates empty lists.

adj = defaultdict(list)
for a, b in edges:
    adj[a].append(b)

3. Weighted: store (neighbor, cost) pairs.

for a, b, cost in edges:
    adj[a].append((b, cost))

"""

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # 1. edges count check, A tree with n nodes has exactly n - 1 edges, so anything else fails right away.
        if len(edges) != n - 1:
            return False

        # 2. Build the adjacency list. Each edge is undirected, so you add it in both directions.
        # adj = [[] for _ in range(n)]   # shorter expression
        adj = []
        for i in range(n):
            adj.append([])

        for a, b in edges:  # a, b are two verticies at the ends of one edge.
            adj[a].append(b)
            adj[b].append(a)

        # 3: DFS from node 0. Mark a node visited when push it, so no node goes on the stack twice.
        visited = {0} # {} is a set, A set is used because checking x in visited is instant.
        stack = [0] 
        while stack: # keeps looping as long as the stack isn't empty
            node = stack.pop()
            for neighbor in adj[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)

        # 4. Check if DFS has reached every V
        # return len(visited) == n  # shorter expression
        if len(visited) == n:
            return True
        else:
            return False

        
        