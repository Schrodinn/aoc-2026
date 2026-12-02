from collections import Counter
from itertools import islice

with open("day1.in", "r") as f:
  ids = [int(id) for id in f.readlines()]

print("=== Phase 1 ===")
freq = Counter(ids)
out = 1
for k, _ in freq.most_common(3):
  print(k)
  out = out * k
print(out)

print("=== Phase 2 ===")
out = 1
for k, _ in freq.most_common()[-3:]:
  print(k)
  out = out * k
print(out)