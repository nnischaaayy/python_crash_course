#A list comprehension allows you to generate a list in one line of code. 
#A list comprehension combines the for loop and the creation of new elements into one line, and automatically appends each new element.
squares = [value ** 2 for value in range(1,11)]
print(squares)
#We begin with a descriptive name for the list, here squares.
#Next, we open a set of square brackets and define the expression for the values we want to store in the new list.
#Then, we write a for loop to generate the numbers we want to feed into the expression, and close the expression, and close the square the brackets.
