# Approach A: DFS
# Approach B: Union-Find

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # # Approach A: DFS
        # # 1. build an adjacency list
        # adj = [[] for i in range(n)]
        # for a, b in edges:
        #     adj[a].append(b)
        #     adj[b].append(a)

        # # 2. DFS
        # visited = set()
        # count = 0
        # stack = [0] 

        # for start in range(n):     # outer loop: find new conpoments
        #     if start in visited: # if start node is visited, skip it
        #         continue
        #     count += 1 # if the node has not been visited, +1 compoments count
        #     visited.add(start)
        #     stack = [start] # equivalent to: stack = []; stack.append(start) -> create a new list contains only [start]
        #     while stack: 
        #         node = stack.pop()
        #         for neighbor in adj[node]:
        #             if neighbor not in visited:
        #                 visited.add(neighbor)
        #                 stack.append(neighbor)

        # return count

        # Approach B: Union Find
        Parent = list(range(n))
        count = n
    
        def find(x):
            if Parent[x] != x:
                return find(Parent[x])
            return x

        for a, b in edges: # Find the root of each end
            root_a = find(a)
            root_b = find(b)
            if root_a == root_b: 
                continue
            Parent[root_a] = root_b
            count -= 1

        
        return count
        