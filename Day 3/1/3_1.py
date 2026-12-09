#################################################################
###### https://adventofcode.com/2026/day/3 #######################
#################################################################

import numpy as np

file = "input.txt"

DAY_NO = "3"
PART = "1"

file_path_base = "Day " + DAY_NO + "/misc/"

with open(file_path_base + file, "r") as fd:
	rawInput = fd.readlines()

height = len(rawInput)
width = len(rawInput[0].strip('\n'))

print(f"{width}, {height}")

arr = np.zeros((width, height), dtype=int)
print(arr)

for row_index, row in enumerate(rawInput):
  clean_row = row.strip('\n')
  for entry_index, entry in enumerate(clean_row):
    if entry == "#":
      arr[row_index][entry_index] = 1

total = 0
print(arr)

for row_index, row in enumerate(arr):
  for entry_index, entry in enumerate(row):
    if entry:
      for cast in range(1, width-entry_index):
         if arr[row_index][entry_index + cast] and (row_index + cast) < height:
            is_square = arr[row_index][entry_index] and arr[row_index][entry_index + cast] and arr[row_index + cast][entry_index + cast] and arr[row_index + cast][entry_index]
            total += is_square

print(total)