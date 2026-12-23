## Graph: Find the Town Judge

# Write the find_judge(n, trust) function.
# A town has n people, numbered 1 to n. Return the town judge's number, 
# or -1 if there isn't one.

def find_judge(n, trust):
  score = [0] * (n + 1)

  for start, end in trust:
    score[start] -= 1
    score[end] += 1

  for person in range(1, n + 1):
    if score[person] == n - 1:
      return person
  return -1

print(find_judge(2, [[1, 2]]))
print(find_judge(3, [[1, 3], [2, 3]]))
print(find_judge(3, [[1, 3], [2, 3], [3, 1]]))
"""
  EXPECTED OUTPUT:
  ----------------
  2
  3
  -1
"""
