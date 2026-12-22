## Graph: Weighted Add Edge

# Write add_edge(v1, v2, weight) for a weighted graph.
# Connect v1 and v2 with an edge of weight, and return True. 
# If either vertex isn't in the graph, change nothing and return False.

class Graph:
  def __init__(self):
    self.adj_list = {}

  def add_edge(self, v1, v2, weight):
    if v1 in self.adj_list and v2 in self.adj_list:
      self.adj_list[v1][v2] = weight
      self.adj_list[v2][v1] = weight
      return True
    return False

  def print_graph(self):
    for vertex in self.adj_list:
      print(vertex, ':', self.adj_list[vertex])

  def add_vertex(self, vertex):
    if vertex not in self.adj_list:
      self.adj_list[vertex] = {}
      return True
    return False

my_graph = Graph()
my_graph.add_vertex('A')
my_graph.add_vertex('B')
my_graph.add_vertex('C')

print(my_graph.add_edge('A', 'B', 5))
print(my_graph.add_edge('A', 'C', 2))
print(my_graph.add_edge('A', 'B', 7))
print(my_graph.add_edge('A', 'D', 1))
my_graph.print_graph()
"""
  EXPECTED OUTPUT:
  ----------------
  True
  True
  True
  False
  A : {'B': 7, 'C': 2}
  B : {'A': 7}
  C : {'A': 2}
"""
