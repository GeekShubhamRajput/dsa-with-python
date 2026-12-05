## Set: Has Unique Chars

# Write the has_unique_chars function.
# It returns True if every character in string is different, and False 
# if any character shows up more than once.

def has_unique_chars(string):
  my_set = set()
  for char in string:
    if char in my_set:
      return False
    my_set.add(char)
  return True

print(has_unique_chars('abcdefg'))
print(has_unique_chars('hello'))
print(has_unique_chars('abacadaeaf'))
print(has_unique_chars('aA'))
print(has_unique_chars(''))
"""
  EXPECTED OUTPUT:
  ----------------
  True
  False
  False
  True
  True
"""
