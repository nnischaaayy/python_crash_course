#You'll often want to run through all entries in a list, performing the same task woth each item.
#When you want to do the same action with every item in a list, you can use Python's for loop.
#We use loops because it would be repetitive to do the same task for a long list of items.
#Also, we would have to chnage this code each time the list's length changed.
magicians = ["alice", "david", "carolina"]
for magician in magicians:
  print(magician)
#This can be read as "For every magician in the list of magicians, orint the magician's name"

#for magician in magicians:
#This line tells Python to retrieve the first value from thr list magicians and associate it with the variable magician.
#print(magician)
#Python then prints the current value of magician, which is "alice"
#Because the list contains more vlues, Python returns to the first line of the loop.
#It then retrieves the next name in the list "david" and associates that value with the variable magician. 
#magician is a temporary variable that will be associated with each value in the list anf we can choose any name that we want for the temporary variable.
