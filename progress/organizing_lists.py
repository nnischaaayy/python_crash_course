#Sorting a List Permanently with the sort() Method
#Used to change the order of list to store them alphabetically.
cars = ["bmw", "audi", "toyota", ]
cars.sort()
print(cars)
#You can also sort this in reverse-alphabetical order by passing the argument reverse+True to the sort() method.
cars.sort(reverse=True)
print(cars)

#Sorting a List Temporarily with the sorted() Function
#To maintain the original order of a llist but present it in a sorted order, you can use the sorted() function.
#The sorted() function lets you display your list in a particular order, but doesn't affect the actual order of the list.
cars1 = ["toyota", "bmw", "subaru", "audi"]
print(sorted(cars1))
print(cars1)
#The sorted() function can also accept a reverse=True argument if you want to display a list in reverse-aphabetical order.

#Printing a List in Reverse Order
#To reverse the original order of the list, you can use the reverse() method. 
cars1.reverse()
print(cars1)
#It just reverses the order of the list, it doesn't sort backward alphabetically.
#It changes the order of a list permanently.

#Finding the Length of a List
#You can find the length of a list by using the len() function.
print(len(cars1))