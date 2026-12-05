# Set: Remove Duplicates

# Write the remove_duplicates function.
# It returns a new list that holds each value from my_list once.

def remove_duplicates(my_list):
  new_list = list(set(my_list))
  return new_list

my_list = [1, 2, 3, 4, 1, 2, 5, 6, 7, 3, 4, 8, 9, 5]
new_list = remove_duplicates(my_list)
print(new_list)
print(my_list)
print(remove_duplicates([7, 7, 7, 7]))
print(remove_duplicates([]))
"""
  EXPECTED OUTPUT:
  ----------------
  [1, 2, 3, 4, 5, 6, 7, 8, 9]
  [1, 2, 3, 4, 1, 2, 5, 6, 7, 3, 4, 8, 9, 5]
  [7]
  []
"""
