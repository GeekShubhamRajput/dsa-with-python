## HT: Two Sum

# Write the two_sum function.
# It returns the indexes of two numbers in nums that add up to target, 
# as a list [i, j], or [] if no two numbers do.

def two_sum(nums, target):
  num_dict = {}
  for index, num in enumerate(nums):
    complement = target - num

    if complement in num_dict:
      return [num_dict[complement], index]

    num_dict[num] = index
  return []

print(two_sum([5, 1, 7, 2, 9, 3], 10))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
print(two_sum([1, 2, 3, 4, 5], 10))
print(two_sum([], 0))
"""
  EXPECTED OUTPUT:
  ----------------
  [1, 4]
  [1, 2]
  [0, 1]
  []
  []
"""
