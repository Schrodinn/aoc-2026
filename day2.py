from collections import Counter

waypoints = "roygbv"
with open("day2.in", "r") as f:
  program = f.readline()

print("=== Phase 1 ===")
def run_program(program: str):
  i = 0 # program idx
  j = 1 # waypoint idx
  k = ""
  while i < len(program):
    modulo_j = j%len(waypoints)
    if program[i] == waypoints[modulo_j]:
      k += waypoints[modulo_j]
      i += 1
    j += 1
  return j-1
print(run_program(program))

print("=== Phase 2 ===")
freq = Counter(program)
new_program = ""
for c in "oygbvr"[::-1]:
  while c in freq and freq.get(c) > 0:
    new_program += c
    freq[c] -= 1
print(run_program(new_program))