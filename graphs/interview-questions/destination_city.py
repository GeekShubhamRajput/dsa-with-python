## Graph: Destination City

# Write the dest_city(paths) function.
# Each path [a, b] goes one way, from city a to city b. Return the destination, 
# the one city with no path going out.

def dest_city(paths):
  source = set()
  destination = set()

  for start, end in paths:
    source.add(start)
    destination.add(end)
  return (destination - source).pop()

print(dest_city([['London', 'New York'], ['New York', 'Lima'], ['Lima', 'Sao Paulo']]))
print(dest_city([['B', 'C'], ['D', 'B'], ['C', 'A']]))
print(dest_city([['C', 'D'], ['A', 'B'], ['B', 'C']]))
"""
  EXPECTED OUTPUT:
  ----------------
  Sao Paulo
  A
  D
"""
