## HT: Group Anagrams

# Write the group_anagrams function.
# It puts words that are anagrams of each other in the same group, and returns 
# a list of lists, one list per group.

def group_anagrams(strings):
  anagram_groups = {}
  for string in strings:
    sort_str = ''.join(sorted(string))

    if sort_str in anagram_groups:
      anagram_groups[sort_str].append(string)
    else:
      anagram_groups[sort_str] = [string]

  return list(anagram_groups.values())

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print(group_anagrams(["abc", "cba", "bac", "foo", "bar"]))
print(group_anagrams(["listen", "silent", "triangle", "integral", "garden", "ranged"]))
print(group_anagrams(["aab", "abb", "ad", "bc"]))
"""
  EXPECTED OUTPUT:
  ----------------
  [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
  [['abc', 'cba', 'bac'], ['foo'], ['bar']]
  [['listen', 'silent'], ['triangle', 'integral'], ['garden', 'ranged']]
  [['aab'], ['abb'], ['ad'], ['bc']]

"""
