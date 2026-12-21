## Graph: Directed Remove Vertex

# Write remove_vertex(vertex) for a directed graph.
# Remove vertex and every edge into it or out of it, and return True. 
# If it isn't in the graph, change nothing and return False.

class Graph:
  def __init__(self):
    self.adj_list = {}

  def remove_vertex(self, vertex):
    if vertex in self.adj_list:
      for other_vertex in self.adj_list:
        self.adj_list[other_vertex].discard(vertex)
      del self.adj_list[vertex]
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

  def add_edge(self, v1, v2):
    if v1 in self.adj_list and v2 in self.adj_list:
      self.adj_list[v1].add(v2)
      return True
    return False

  def remove_edge(self, v1, v2):
    if v1 in self.adj_list and v2 in self.adj_list:
      self.adj_list[v1].discard(v2)
      return True
    return False

my_graph = Graph()
for vertex in ['A', 'B', 'C', 'D']:
  my_graph.add_vertex(vertex)
my_graph.add_edge('A', 'B')
my_graph.add_edge('B', 'C')
my_graph.add_edge('C', 'B')
my_graph.add_edge('D', 'B')
my_graph.add_edge('D', 'C')

print(my_graph.remove_vertex('B'))
print(my_graph.remove_vertex('B'))
my_graph.print_graph()
"""
  EXPECTED OUTPUT:
  ----------------
  True
  False
  A : set()
  C : set()
  D : {'C'}
"""
