## Graph: Minimum Vertices to Reach All Nodes

# Write the find_smallest_set_of_vertices(n, edges) function.
# A directed graph has n vertices, numbered 0 to n - 1. 
# Return the fewest vertices you need to start from to reach every vertex, 
# as a list in increasing order.

def find_smallest_set_of_vertices(n, edges):    
  incoming = set()
  result = []
  
  for start, end in edges:
    incoming.add(end)
  
  for vertex in range(n):
    if vertex not in incoming:
      result.append(vertex)

  return result

print(find_smallest_set_of_vertices(6, [[0, 1], [0, 2], [2, 5], [3, 4], [4, 2]]))
print(find_smallest_set_of_vertices(5, [[0, 1], [2, 1], [3, 1], [1, 4], [2, 4]]))
print(find_smallest_set_of_vertices(3, []))
"""
  EXPECTED OUTPUT:
  ----------------
  [0, 3]
  [0, 2, 3]
  [0, 1, 2]
"""
