## Set: Longest Consecutive Sequence

# Write the longest_consecutive_sequence function.
# It returns the length of the longest run of consecutive numbers in nums, 
# like 1, 2, 3, 4. The numbers can be anywhere in the list, in any order.

def longest_consecutive_sequence(nums):
  num_set = set(nums)
  longest_sequence = 0

  for num in num_set:
    if num - 1 not in num_set:
      current = num
      count = 1

      while (current + 1) in num_set:
        current += 1
        count += 1

      longest_sequence = max([longest_sequence, count])
  return longest_sequence

print(longest_consecutive_sequence([100, 4, 200, 1, 3, 2]))
print(longest_consecutive_sequence([1, 2, 3, 5, 6, 7, 8, 10]))
print(longest_consecutive_sequence([1, 2, 2, 3]))
print(longest_consecutive_sequence([100, 4, 200]))
print(longest_consecutive_sequence([]))
"""
  EXPECTED OUTPUT:
  ----------------
  4
  4
  3
  1
  0
"""
