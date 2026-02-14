#Lists work well for storing collections of items that that can change throughout the life of a program.
#However, sometimes you will want to create a list of items that cannot change.
#Python refers to values that cannot change as immutable, and an immutable list is called a tuple.

#Defining a Tuple
#A tuple looks just like a list, except you use parentheses instead of square brackets. 
dimensions = (200, 50)
print(dimensions[0])
print(dimensions[1])

dimensions[0] = 250 #This shos error as we are trying to alter a tuple, which can't be done to that type of object.
print(dimensions)