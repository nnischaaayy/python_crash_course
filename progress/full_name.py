first_name = "ada"
last_name = "lovelace"
fullname = f"{first_name} {last_name}"
print(fullname)
#To insert a variable's value in a string, place the letter f immediately before
#the opening quotation mark.
#Put braces i.e {} around the name or names of the variable you want to use the string.
#Python will replace each variable with its value when the string is displayed.
#These strings are called F-strings. The f is for format.
print(f"Hello, {fullname.title()}")