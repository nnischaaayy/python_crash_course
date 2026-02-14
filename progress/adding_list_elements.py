#Appending Elements to the End of a List
#The simplest way to add a new element to a list is to append the item to the list.
#When you append an item to a list, the new element is added to the end of the list.
motorcycles = ["honda", "yamaha", "suzuki"]
print(motorcycles)

motorcycles.append("ducati")
print(motorcycles)
#With the append() method, you can start with an empty list and then add items to the list using a series of append() calls.
cars = []
cars.append("honda")
cars.append("hyundai")
cars.append("skoda")
print(cars)


#Inserting Elements into a List
#You can add a new element at any position in your list by using the insert() method.
#You do this by specifying the index of the new element and th evalue of the new item:
motorcycles.insert(0, "ktm") 
print(motorcycles)
#This operation shifts every other value in the list one position to the right.