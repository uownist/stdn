names = ["comrade", "jason", "uownist", "lucia"]

for name in names:
    print(f"welcome, {name.title()}")
    print(f"nice to meet u... {name.upper()}")
    print("---------------------")


print("\n")


print("------ the loop ended ------")

print("\n")

# =================================
# HOMEWORK
# =================================

# 1. create a list of at least three of your favorite foods or hobbies. use a for loop to print each item on by one.
fav_foods = ["mango", "apple", "lichi", "biriyani", "tehari"]

for food in fav_foods:
    print(food)


print("\n")

# 2. modify the loop so that instead of printing just the item, it prints a full sentence for each one. example: "I enjoy playing cricket."
for food in fav_foods:
    print(f"i love {food}")


print("\n")

# 3. after the loop, print a final message outside the loop that summarizes your preference. example: "I really enjoy these activities everyday."
for food in fav_foods:
    print(f"i love {food}")
    print("And I really enjoy these activities everyday")
    print("-------")


print("\n")

# 4. create a list of at least four friends or classmates. use a for loop to greet each person. example: "Hello John, welcome!"
friends = ["shovon", "abid", "abiyan", "fardin", "mushfiq"]

for frnd in friends:
    print(f"hellao {frnd}, welcome!".title())


print("\n")


# 5. modify that loop to print two line for each person: A welcome message, and a second line like "Nice to have you here, John."
for frnd in friends:
    print(f"hellao {frnd}, welcome! nice to have you here {frnd}.".title())


print("\n")

# 6. create a list of at least three animals or objects you like. use a for loop to print a statement about each item. example: "A cat is very independent."
animals = ["dog", "cat", "bird"]

for poshu in animals:
    print(f"a {poshu} is very independent.".capitalize())


# 7. add a final message outside the loop that connects all items with a common idea. example: "All of these make list more interesting!"
print("All of these make life more interesting!")

print("\n")

# 8. challenge: create a list and use a loop to: - print aeach item in uppercase, - print each item in title case, - print a custom sentense for each item. make sure to properly use indentation for loop vs outside code
characters = ["dani", "jason", "lucia", "franklin", "trevor"]

for char in characters:
    # uppercase
    print(f"uppercase ---> {char.upper()}")

    # lowercase
    print(f"lowercase ---> {char.lower()}")

    # make sentence each item
    print(f"I know about {char.title()}")

    print("----------")
