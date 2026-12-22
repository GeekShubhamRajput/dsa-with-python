## Graph: Weighted Remove Edge

# Write remove_edge(v1, v2) for a weighted graph.
# Remove the edge between v1 and v2 from both dictionaries, and return True. 
# If either vertex isn't in the graph, change nothing and return False.

class Graph:
  def __init__(self):
    self.adj_list = {}

  def remove_edge(self, v1, v2):
    if v1 in self.adj_list and v2 in self.adj_list:
      if v2 in self.adj_list[v1]:
        del self.adj_list[v1][v2]
        del self.adj_list[v2][v1]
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

  def add_edge(self, v1, v2, weight):
    if v1 in self.adj_list and v2 in self.adj_list:
      self.adj_list[v1][v2] = weight
      self.adj_list[v2][v1] = weight
      return True
    return False

my_graph = Graph()
my_graph.add_vertex('A')
my_graph.add_vertex('B')
my_graph.add_vertex('C')
my_graph.add_edge('A', 'B', 5)
my_graph.add_edge('A', 'C', 2)

print(my_graph.remove_edge('A', 'B'))
print(my_graph.remove_edge('A', 'B'))
print(my_graph.remove_edge('A', 'D'))
my_graph.print_graph()
"""
  EXPECTED OUTPUT:
  ----------------
  True
  True
  False
  A : {'C': 2}
  B : {}
  C : {'A': 2}
"""
