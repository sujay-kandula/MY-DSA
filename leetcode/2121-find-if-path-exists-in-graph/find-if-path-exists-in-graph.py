class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        visited=[False]*n
        adjlist=[[]*n for i in range(n)]
        for i in range(len(edges)):
            src=edges[i][0]
            dest=edges[i][1]
            adjlist[src].append(dest)
            adjlist[dest].append(src)
        return self.path(visited,adjlist,destination,source)
    def path(self,visited,edges,destination,node):
        if node == destination:
            return True
        visited[node]=True
        for n in edges[node]:
            if not visited[n]:
                if self.path(visited,edges,destination,n):
                    return True
        return False
