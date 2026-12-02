#################################################################
###### https://adventofcode.com/2026/day/2 #######################
#################################################################

file = "input.txt"

DAY_NO = "2"
PART = "1"

file_path_base = "Day " + DAY_NO + "/misc/"

with open(file_path_base + file, "r") as fd:
	rawInput = fd.readlines()

WAYSTR="roygbv"

instructions = rawInput[0]

dist = 0

total = 0
def moveforward(curPos, instr):
  curIndex = WAYSTR.find(curPos)
  nxtIndex = WAYSTR.find(instr)
  print(curIndex, nxtIndex)
  dif = nxtIndex - curIndex
  if dif <= 0:
    move = 6 + dif
  else:
    move = dif
  return move
pos = "r"
for instr in instructions:
  print(instr)
  total += moveforward(pos, instr)
  pos = instr

print(total)

