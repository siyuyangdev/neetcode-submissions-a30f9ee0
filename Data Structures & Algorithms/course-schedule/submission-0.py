class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # solutions: DFS to detect a directed cycle or Kahn algorithms
        # in order to complete all course, graph must be a DAG
        # use 3 state: 0 - white - unvisited, 1 - gray - visiting, 2 - black - finished
        # Time and Space complexity: O(V + E)

        
        # Step 1: Construct adjacency list
        graph = []

        for i in range(numCourses):
            graph.append([])

        for a, b in prerequisites:
            graph[b].append(a)


        # Step 2: Initialize visited array
        visited = []

        for i in range(numCourses):
            visited.append(0)  


        # Step 3: DFS cycle detection
        def dfs(u):
            visited[u] = 1

            for v in graph[u]:

                if visited[v] == 1:
                    return False

                if visited[v] == 2:
                    continue

                if visited[v] == 0:
                    if dfs(v) == False:
                        return False

            visited[u] = 2
            return True

        
        # Step 4: Search the entire graph
        for u in range(numCourses):
            if visited[u] == 0:
                if dfs(u) == False:
                    return False

        return True
