#Removing an Item Using the del Statement
#If you know the position of the item you want to remove from the list, you can use the del statement:
motorcycles = ["honda", "yamaha", "suzuki"]
print(motorcycles)

del motorcycles[0]
print(motorcycles)

#Removing an Item Using the pop() Method
#The pop() method removes the last item in a list, but it lets you work with that item after removing it.
#The term pop comes from thinking of a list as a stack of items and popping one item off the top of the stack.
#In this analogy, the top of stack refers to the end of the list.
popped_motorcycle = motorcycles.pop()
print(popped_motorcycle)

#Popping Items from Any Position in a List
#You can use pop() to remove an item from any position in a list by including the index of the item you wan to remove in the parentheses:
first_owned = motorcycles.pop(0)
print(f"This first motorcycle I owned was a {first_owned.title()}.")

#Removing an Item by Value
#If you only know the value of the item you want to remove, you can use the remove() method.

cars = ["toyota", "hyundai", "honda"]
print(cars)

cars.remove("honda")
print(cars)
#The remove() method deletes only the first occurrence of the value you specify. If there is a possibility the value appears more than once , you'll need to use a loop to make sure all occurrences of the value are removed.
cars.insert(0, "maruti")
print(cars)