## Graph: Maximal Network Rank

# Write the maximal_network_rank(n, roads) function.
# There are n cities, numbered 0 to n - 1, and roads between them. 
# Return the highest rank of any two different cities.

def maximal_network_rank(n, roads):
  degree = [0] * n
  connected = set()

  for a, b in roads:
    degree[a] += 1
    degree[b] += 1
    connected.add((a, b))
    connected.add((b, a))

  max_rank = 0
  for city1 in range(n):
    for city2 in range(city1 + 1, n):
      rank = degree[city1] + degree[city2]

      if (city1, city2) in connected:
        rank -= 1

      max_rank = max(max_rank, rank)

  return max_rank

print(maximal_network_rank(4, [[0, 1], [0, 3], [1, 2], [1, 3]]))
print(maximal_network_rank(5, [[0, 1], [0, 3], [1, 2], [1, 3], [2, 3], [2, 4]]))
print(maximal_network_rank(8, [[0, 1], [1, 2], [2, 3], [2, 4], [5, 6], [5, 7]]))
"""
  EXPECTED OUTPUT:
  ----------------
  4
  5
  5
"""
