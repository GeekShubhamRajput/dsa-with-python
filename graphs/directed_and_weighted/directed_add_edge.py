## Graph: Directed Add Edge

# Write add_edge(v1, v2) for a directed graph.
# Add an edge from v1 to v2, and return True. If either vertex isn't in the graph,
# change nothing and return False.

class Graph:
  def __init__(self):
    self.adj_list = {}

  def add_edge(self, v1, v2):
    if v1 in self.adj_list and v2 in self.adj_list:
      self.adj_list[v1].add(v2)
      return True
    return False

  def print_graph(self):
    for vertex in self.adj_list:
      edges = self.adj_list[vertex]
      if isinstance(edges, set) and edges:
        edges = '{' + ', '.join(repr(e) for e in sorted(edges)) + '}'
      print(vertex, ':', edges)

  def add_vertex(self, vertex):
    if vertex not in self.adj_list:
      self.adj_list[vertex] = set()
      return True
    return False

my_graph = Graph()
my_graph.add_vertex('A')
my_graph.add_vertex('B')
my_graph.add_vertex('C')

print(my_graph.add_edge('A', 'B'))
print(my_graph.add_edge('A', 'C'))
print(my_graph.add_edge('A', 'B'))
print(my_graph.add_edge('A', 'D'))
my_graph.print_graph()
"""
  EXPECTED OUTPUT:
  ----------------
  True
  True
  True
  False
  A : {'B', 'C'}
  B : set()
  C : set()
"""
