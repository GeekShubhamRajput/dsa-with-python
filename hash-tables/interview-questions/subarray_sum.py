## HT: Subarray Sum

# Write the subarray_sum function.
# It finds a run of numbers that sit next to each other in nums and add up to target,
# and returns [start, end], the first and last index of that run. If there's no such run,
# it returns [].

def subarray_sum(nums, target):
  prefix_sum = 0
  sum_indices = { 0: -1 }

  for index, num in enumerate(nums):
    prefix_sum += num

    required_sum = prefix_sum - target

    if required_sum in sum_indices:
      return [sum_indices[required_sum] + 1, index]
    
    sum_indices[prefix_sum] = index
  
  return []

print(subarray_sum([1, 2, 3, 4, 5], 9))
print(subarray_sum([-1, 2, 3, -4, 5], 0))
print(subarray_sum([2, 3, 4, 5, 6], 3))
print(subarray_sum([5, -3, 1], 3))
print(subarray_sum([1, 5, 2], 3))
"""
  EXPECTED OUTPUT:
  ----------------
  [1, 3]
  [0, 3]
  [1, 1]
  [0, 2]
  []
"""
