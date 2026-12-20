#################################################################
###### https://adventofcode.com/2026/day/5 #######################
#################################################################

file = "test.txt"

DAY_NO = "5"
PART = "1"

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

displayed_numbers = []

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

for first in buttons:
  display = 0
  display1 = decode(first, display)
  for second in [*buttons, -1]:
    if second == -1:
      if display1 in displayed_numbers:
        continue
      else:
        displayed_numbers.append(display1)
      total += display1
      count += 1
      continue
    else:
      display2 = decode(second, display1)

    for third in [*buttons, -1]:
      if third == -1:
        if display2 in displayed_numbers:
          continue
        else:
          displayed_numbers.append(display2)
        total += display2
        count += 1
        continue
      else:
        display3 = decode(third, display2)
        print(first, second, third, display1, display2, display3)
        if display3 in displayed_numbers:
          continue
        else:
          displayed_numbers.append(display3)
        count += 1

      total += display3

print(total, count, sorted(displayed_numbers))