x = False

print(not x) #prints true boolean as the not operator will return the opposite boolean value

log_in = False

if not log_in:
    print("Please log in")
else:
    print("You are now logged in") #This will pr

list = []

if not list:
    print("The list is empty") #list variable becomes true as the empty list is a falsey value
else:
    print("The list is not empty")

empty_string = ""

if not empty_string: #empty_string becomes true as the empty string is a falsey value
    print("There is no string")
else:
    print(f"The string is: {empty_string}")