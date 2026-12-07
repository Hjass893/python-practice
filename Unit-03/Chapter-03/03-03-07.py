m = int(input())

for k in range(m, 0, -1):
  spaces = " " * (m - k)
  pattern = "10" * (k - 1) + "1"
  print(spaces + pattern)