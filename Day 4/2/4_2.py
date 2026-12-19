#################################################################
###### https://adventofcode.com/2026/day/4 #######################
#################################################################
import math
import numpy as np

file = "input.txt"

DAY_NO = "4"
PART = "2"

file_path_base = "Day " + DAY_NO + "/misc/"

with open(file_path_base + file, "r") as fd:
  rawInput = fd.readlines()



barcodes = ''
for barcode in rawInput:
  barcodes += barcode.strip("\n")

barcodes = [barcodes]

print(barcodes)

def match_chars(char1, char2):
  is_q1 = char1 == "?"
  is_q2 = char2 == "?"
  if is_q1 or is_q2:
    return True, char1
  else:
    return char1 == char2, char1



def compare_strings(string1, string2):
  str1_len = len(string1)
  str2_len = len(string2) # should be short
  assert(str1_len >= str2_len)

  # print(f"Number of times to replicate {modulus}")
  # assert(not string2.count("?"))
  # iterate_length = min(str1_len, str2_len)
  dif = False
  q_arr = [0] * str2_len
  # print(q_arr)

  for index in range(str1_len):
    val1 = string1[index]
    if index < str2_len:
      val2 = string2[index]
    else: # we are on a second + looop and need to track previous matches
      val2 = q_arr[index % str2_len]

    is_match, match_value = match_chars(val1, val2)

    if is_match:
      if index < str2_len or match_value != "?":
        q_arr[index % str2_len] = match_value
        # print(q_arr)
      continue
    else:
      dif = True
      break
  return dif


def number_of_unique_letters(barcode):
  mydict = {}
  for i in barcode:
    if i == "?":
      continue
    if i in mydict:
      mydict[i] += 1
    else:
      mydict[i] = 1
  return len(mydict)


total = 0

for barcode in barcodes:
  print("--------------------------")
  print(f"Working on barcode {barcode}")
  barcode_length = len(barcode)
  no_qs = barcode.count("?")
  if no_qs == barcode_length:
    print(f"All ? - {barcode}, any code works, min 1")
    total += 1
    continue
  if no_qs == barcode_length - 1:
    print(f"Only 1 valid letter, min is 1")
    total += 1
    continue

  no_of_unique_letters = number_of_unique_letters(barcode)
  print(f"has {no_of_unique_letters} unique letters")
  for i in range(no_of_unique_letters, barcode_length + 1):
    barcode_snip = barcode[0:i]
    print(f"Trying {barcode_snip}")

    # if barcode_snip.count("?") == len(barcode_snip):
    #   print("Current code is all ?, moving on")
    #   continue

    replicated_bcode = barcode_snip * (barcode_length//i + 1)
    print(f"comparing {barcode} and {barcode_snip}")
    isdif = compare_strings(barcode, barcode_snip)
    if not isdif:
      print(f"bcode {barcode_snip} -> {replicated_bcode} == {barcode}, length is {i}")
      total += i
      break
  else:
    break

print(total)
