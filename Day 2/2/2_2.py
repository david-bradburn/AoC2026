#################################################################
###### https://adventofcode.com/2026/day/2 #######################
#################################################################

file = "input.txt"

DAY_NO = "2"
PART = "2"

file_path_base = "Day " + DAY_NO + "/misc/"

with open(file_path_base + file, "r") as fd:
	rawInput = fd.readlines()

WAYSTR="roygbv"

instructions = rawInput[0]

dist = 0

total = 0

total_rs = instructions.count('r')
total_os = instructions.count('o')
total_ys = instructions.count('y')
total_gs = instructions.count('g')
total_bs = instructions.count('b')
total_vs = instructions.count('v')

prog2 = ""
for i in range(total_rs):
   prog2 += "r"
for i in range(total_vs):
   prog2 += "v"
for i in range(total_bs):
   prog2 += "b"
for i in range(total_gs):
   prog2 += "g"
for i in range(total_ys):
   prog2 += "y"
for i in range(total_os):
   prog2 += "o"

tmp = total_rs*6 + 5 + 6*(total_vs-1) + 4 + 6*(total_gs-1) + 5 + 6*(total_ys-1) + 5 + 6*(total_os-1) # figured out a cheat
print(prog2)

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

for instr in prog2:
  print(instr)
  total += moveforward(pos, instr)
  pos = instr

print(total)
print(tmp)

