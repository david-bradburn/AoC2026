#################################################################
###### https://adventofcode.com/2026/day/2 #######################
#################################################################

file = "input.txt"

DAY_NO = "1"
PART = "2"

file_path_base = "Day " + DAY_NO + "/misc/"

with open(file_path_base + file, "r") as fd:
	rawInput = fd.readlines()

cleanInput = [int(i.strip("\n")) for i in rawInput]
print(cleanInput)

mydict={}
for entry in cleanInput:
  print(mydict)
  entryKey = f"{entry}"
  if entryKey in mydict:
    mydict[entryKey] = mydict[entryKey] + 1
  else:
    mydict[entryKey] = 1

print(mydict)
mydict = sorted(mydict, key=mydict.get)
print(mydict)
snip_dict = mydict[0:3]
print(snip_dict)

prod = 1
for i in snip_dict:
  prod *= int(i)

print(prod)
