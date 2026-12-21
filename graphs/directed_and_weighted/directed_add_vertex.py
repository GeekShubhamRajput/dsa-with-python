## Graph: Directed Add Vertex

# Write add_vertex(vertex) for a directed graph.
# Add vertex with no edges, and return True. If it's already in the graph, 
# change nothing and return False.

class Graph:
  def __init__(self):
    self.adj_list = {}

  def add_vertex(self, vertex):
    if vertex not in self.adj_list.keys():
      self.adj_list[vertex] = set()
      return True
    return False

  def print_graph(self):
    for vertex in self.adj_list:
      edges = self.adj_list[vertex]
      if isinstance(edges, set) and edges:
        edges = '{' + ', '.join(repr(e) for e in sorted(edges)) + '}'
      print(vertex, ':', edges)

my_graph = Graph()
print(my_graph.add_vertex('A'))
print(my_graph.add_vertex('B'))
my_graph.adj_list['A'].add('B')
print(my_graph.add_vertex('A'))
my_graph.print_graph()
"""
  EXPECTED OUTPUT:
  ----------------
  True
  True
  False
  A : {'B'}
  B : set()
"""
