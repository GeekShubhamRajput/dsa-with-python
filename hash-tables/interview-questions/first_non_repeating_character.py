# HT: First Non-Repeating Character

# Write the first_non_repeating_char function.
# It returns the first character in string that appears only once, 
# or None if there isn't one.

def first_non_repeating_char(string):
  char_counts = {}
  for char in string:
    char_counts[char] = char_counts.get(char, 0) + 1

  for char in string:
    if char_counts[char] == 1:
      return char
  return None 

print(first_non_repeating_char('leetcode'))
print(first_non_repeating_char('loveleetcode'))
print(first_non_repeating_char('hello'))
print(first_non_repeating_char('aabbcc'))
"""
  EXPECTED OUTPUT:
  ----------------
  l
  v
  h
  None
"""
