#To make a slice, you specify thr index of the first and last elements you want to work with.
players = ["charles", "michael", "martina", "lana", "florence"]
print(players[0:3])
#The output retains the structure of the list, and includes the first three players. This code prints a slice of the list.
#If you omit the first index, Python automatically starts your slice at the beginning of the list:
print(players[:4])
#Similarly
print(players[2:])#goes till the end of list
#If we want to output the last n number of items from a list:
print(players[-3:])#gives the names of last three players because we used negative index
#A third value in the slice tells Pythons how many item sto skip between items in the specified range.