## Set: Find Pairs

# Write the find_pairs function.
# It returns every pair of numbers, one from arr1 and one from arr2, 
# that adds up to target. Each pair is a tuple (number from arr1, number from arr2).

def find_pairs(arr1, arr2, target):
  set1 = set(arr1)
  pairs = []
  for num in arr2:
    complement = target - num
    if complement in set1:
      pairs.append((complement, num))
  return pairs

arr1 = [1, 2, 3, 4, 5]
arr2 = [2, 4, 6, 8, 10]
target = 7

pairs = find_pairs(arr1, arr2, target)
print(pairs)
print(find_pairs([1, 2, 3, 5], [1, 3, 4, 5], 6))
print(find_pairs([1, 2, 3], [4, 5, 6], 10))
"""
  EXPECTED OUTPUT:
  ----------------
  [(5, 2), (3, 4), (1, 6)]
  [(5, 1), (3, 3), (2, 4), (1, 5)]
  []
"""
