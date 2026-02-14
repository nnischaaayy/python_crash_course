#Using the range() function
#Python's range function makes it easier to generate a series of numbers.
for value in range(1, 5):
  print(value)
#The range() function causes Python to start counting at the first value you give it and it stops when it reaches the second value you provide.
#Because it stops at that second value, the output never contains the end value.
#That is why in this code, it prints the numbers 1 through 4 stopping when reaching 5.
#You can also pass range() only on eargument, and it will start the equence of numbers at 0.
#For example, range(6) will return the numbers from 0 through 5.

#Using range() to Make a List of Numbers
numbers = list(range(1,6))
print(numbers)
#We can also use the range() function to tell Python to skip numbers in a given range.
#If you pass a third argument to range(), Python uses that value as a step size when generating nummbers.
even_numbers = list(range(2,11,2))
print(even_numbers)
#Here the function starts with the value 2 and then adds 2 to that value.
squares = []
for value in range(1,11):
  square = value ** 2
  squares.append(square)
print(squares)
#OR
squares = []
for value in range(1,11):
  squares.append(value**2)
print(squares)