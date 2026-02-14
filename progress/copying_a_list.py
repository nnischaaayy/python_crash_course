#To copy a list, you can make a slice that includes the entire original list by omitting the first index anf second index([:]).
#This tells python to make a slice that starts at the first item and ends at the end item, producin g acopy of the entire list.
my_foods = ["pizza", "pasta", "burger"]
friend_foods = my_foods[:]
print(my_foods)
print(friend_foods)
#If we simply set friends_foods equal to my_foods, we would not produce 2 separate lists but rather we tell Python to aassociate this new variable with the list that is already associated with my_foods, so now both variables point to the sam elist.
#So any changes to on elist will reflect in the other as both variables are actually pointing to the same list.
