## Graph: Find Center of Star Graph

# Write the find_center(edges) function.
# edges lists every edge of a star graph. Return the node at the center.

def find_center(edges):
  if edges[0][0] in edges[1]:
    return edges[0][0]
  return edges[0][1]

print(find_center([[1, 2], [2, 3], [4, 2]]))
print(find_center([[1, 2], [5, 1], [1, 3], [1, 4]]))
print(find_center([[3, 1], [2, 3]]))
"""
  EXPECTED OUTPUT:
  ----------------
  2
  1
  3
"""
