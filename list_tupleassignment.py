# Create a foodlist
foodlist = ["Rice","Beans","Yam","Bread"]
# Add a new food
foodlist.append() = "spaghetti"
print(foodlist)
# Change a food
foodlist[1] = ["Amala"]
print(foodlist)


# Create a list of 5 colours.Use loop to print.
colours = ["Red","Green","Blue","Yellow"]
# "I like the colour" for each colour in the list
for colour in colours:
    print("I like the colour",colour)


# Small Project: Student Register
pupils = []
 while True:
        name = input("Enter Student name('or done' to stop):")
     
    if name.lower() == "done":

     break
    pupils.append(name)
    print("Registered Students:")

    for child in pupils:
     print("-", child)



# Add code to remove a student name
# Make sure students are not registered twice

pupils = []

while True:
    another_name = input("Enter 'add' to register a student, 'remove' to delete a student, or 'done' to stop: ").lower()
    
    if another_name == "done":
        break
    elif action == "add":
        name = input("Enter student name: ")
        pupils.append(name)
        print(f"{name} has been added.")

print("\nRegistered Students:")

