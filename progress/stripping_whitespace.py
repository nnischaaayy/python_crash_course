#Python can look for extra whitespace on the right and left sides of a string.

#To ensure that no whitespace exists on the right side of a string, use the rstrip() method:
favorite_language = "python "
print(favorite_language)
print(favorite_language.rstrip())
#This whitespace is only removed temporarily, To remove the stripped value permanently, you 
#have to associate the stripped value with the variable name
favorite_language = favorite_language.rstrip()

fav_lang = " python "
print(fav_lang.lstrip())
print(fav_lang.rstrip())
print(fav_lang.strip())