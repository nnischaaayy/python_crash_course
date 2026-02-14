#A list is a collection of items in a particular order.
#In python, square brackets [] inidcate a list, and indivisual elements in the list are separated by commas.

bicycles = ["trek", "redline", "specialized"]
print(bicycles)

#Lists are ordered collections, so you can access any element in a list by telling Python the position, or index, of the item desired.
#To access an element in a list, write the name of the list followed by the index of the item enclosed in square brackets.
print(bicycles[0])

#Index positions start at 0, not 1
#Python considers the first item in a list to be at position 0, not position 1.
#The second item in a list has an index of 1 then.
print(bicycles[1])

#Python has a special syntax for accessing the last element in a list. 
#If you ask for the item at index -1, Python always returns the last item in the list:
print(bicycles[-1])

#Using Indivisual Values from a List
#You can use indivisual values from a list just as you would any other variable. 
#Ex. You can use f-strings to create a message based on a value from the list.
message = f"My first bicycle was {bicycles[-1].title()}."
print(message)