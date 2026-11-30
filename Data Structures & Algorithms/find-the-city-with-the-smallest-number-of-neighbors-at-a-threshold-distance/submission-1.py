
class Solution:
    def findTheCity(self, n: int, edges: List[List[int]], distanceThreshold: int) -> int:
        adj_list = [[] for _ in range(n)]

        for u,v, w in edges:
            adj_list[u].append((v,w))
            adj_list[v].append((u,w))

        visiting = set()
        def get_neighbor(curr_city,curr_distance,counted):
            if curr_distance < 0 or curr_city in visiting or curr_city in counted:
                return counted
            if curr_distance ==  0:
                counted.add(curr_city)
                return counted

            visiting.add(curr_city)

            for neigh,w in adj_list[curr_city]:
                get_neighbor(neigh,curr_distance - w,counted)
            visiting.remove(curr_city)
            counted.add(curr_city)
            return counted




        city_counts = [0 for _ in range(n)]
        min_count = float("inf")

        for city in range(n):
            if city == 3:
                pass
            city_counts[city] = len(get_neighbor(city,distanceThreshold,set()))  -1 
            min_count = min(min_count,city_counts[city] )

        print(city_counts)
        for i in range(n-1,-1,-1):
            if min_count == city_counts[i]:
                return i