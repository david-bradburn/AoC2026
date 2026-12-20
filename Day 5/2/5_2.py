#################################################################
###### https://adventofcode.com/2026/day/5 #######################
#################################################################

import sys

file = "test.txt"

DAY_NO = "5"
PART = "2"

file_path_base = "Day " + DAY_NO + "/misc/"

with open(file_path_base + file, "r") as fd:
	rawInput = fd.readlines()


# [A] - 0 , A
# [*A] - 1 , A
# [/A] - 2, A
# [A->B] - 3, A, B
# [oct] - 4
# [bksp] - 5
###

reclim = sys.getrecursionlimit()
sys.setrecursionlimit(reclim*10)


buttons_test = [[0, 9], [1, 9], [2, 2], [3, 1, 9], [4], [5]]
buttons_input = [[3, 1, 9], [0, 5], [2, 3], [3, 0, 1], [4], [0, 9], [1, 7], [5], [1, 9]]

buttons = buttons_input

def appendright(display: int, value:int) -> int:
  strval = str(display)
  if strval == "0":
    return value
  else:
    strval += str(value)
  return int(strval)

def multiply(display:int , value: int) -> int:
  return display*value

def divide(display: int, value: int) -> int:
  return display//value

def exchange(display: int, value1: int, value2: int) -> int:
  strdisp = str(display)
  return int(strdisp.replace(value1, value2))

def octal(display: int) -> int:
  return int(oct(display)[2:])

def backspace(display: int) -> int:
  strdisp = str(display)
  if strdisp == "0" or len(strdisp) ==  1:
    return 0
  else :
    return int(strdisp[:-1])

total = 0
count = 0

displayed_numbers = [0]

def decode(cmd, display) -> int:
  cmd_e = cmd[0]
  match(cmd_e):
    case 0:
      return appendright(display, cmd[1])
    case 1:
      return multiply(display, cmd[1])
    case 2:
      return divide(display, cmd[1])
    case 3:
      return exchange(display, str(cmd[1]), str(cmd[2]))
    case 4:
      return octal(display)
    case 5:
      return backspace(display)

    case _:
      raise Exception("PANIC")

total = 0
def press_button(display):
  for button in buttons:
    print(button, display)
    newdisplay = decode(button, display)
    # print(newdisplay)
    if newdisplay in displayed_numbers:
      continue
    elif len(str(newdisplay)) > 4:
      continue
    else:
      assert(newdisplay not in displayed_numbers)
      displayed_numbers.append(newdisplay)
      # print(displayed_numbers)
      press_button(newdisplay)

      # try:
      #   press_button(newdisplay)
      # except RecursionError:
      #   continue

      print(f"exit recursions")

press_button(0)

for i in displayed_numbers:
  total += i

for i in range(10000):
  if i not in displayed_numbers:
    print(i)

print(total, count, sorted(displayed_numbers))