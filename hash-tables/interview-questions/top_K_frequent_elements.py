## HT: Top K Frequent Elements

# Write the top_k_frequent(nums, k) function.
# Return the k numbers that appear most often, in any order.

def top_k_frequent(nums, k):
  num_freq = {}

  for num in nums:
    num_freq[num] = num_freq.get(num, 0) + 1 

  max_value = sorted(num_freq, key=lambda num: num_freq[num], reverse=True)  
  return max_value[:k]

print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))
print(top_k_frequent([1], 1))
print(top_k_frequent([4, 4, 5, 5, 5, 6], 1))
print(top_k_frequent([7, 3, 7, 3, 7, 9, 3, 7], 2))
"""
  EXPECTED OUTPUT:
  ----------------
  [1, 2]
  [1]
  [5]
  [7, 3]
"""
