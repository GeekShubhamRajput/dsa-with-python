## Graph: Weighted Remove Vertex

# Write remove_vertex(vertex) for a weighted graph.
# Remove vertex and every edge connected to it, and return True. 
# If it isn't in the graph, change nothing and return False.

class Graph:
  def __init__(self):
    self.adj_list = {}

  def remove_vertex(self, vertex):
    if vertex in self.adj_list:
      for other_vertex in self.adj_list[vertex]:
        del self.adj_list[other_vertex][vertex]
      del self.adj_list[vertex]  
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

  def remove_edge(self, v1, v2):
    if v1 in self.adj_list and v2 in self.adj_list:
      if v2 in self.adj_list[v1]:
        del self.adj_list[v1][v2]
        del self.adj_list[v2][v1]
      return True
    return False

my_graph = Graph()
for vertex in ['A', 'B', 'C', 'D']:
  my_graph.add_vertex(vertex)
my_graph.add_edge('A', 'B', 5)
my_graph.add_edge('A', 'C', 2)
my_graph.add_edge('B', 'C', 4)
my_graph.add_edge('C', 'D', 1)

print(my_graph.remove_vertex('B'))
print(my_graph.remove_vertex('B'))
my_graph.print_graph()
"""
  EXPECTED OUTPUT:
  ----------------
  True
  False
  A : {'C': 2}
  C : {'A': 2, 'D': 1}
  D : {'C': 1}
"""
