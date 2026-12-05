print(range(1, 100))
print(list(range(1, 101)))
print(list(range(101)))

# wanna print 10 to 20
print(list(range(10, 21)))

print("\n")

for i in range(1, 101):
    print(f"{i}. ma name is tut tut", end=", ")


print("\n")

for i in range(1, 101):
    print(i**2, end=", ")


print("\n")

for i in range(0, 101, 2):
    print(i, end=", ")


print("\n")

# another way
for i in range(0, 101):
    if i % 2 == 0:
        print(i, end=", ")


print("\n")


# another one :)

empty_list = []

for i in range(0, 101):
    if i % 2 == 0:
        empty_list.append(i)


print(empty_list, end=", ")

print("\n")

# get min and max number on empty_list
print(f"max value ---> {max(empty_list)}")
print(f"min value ---> {min(empty_list)}")

# sum of total nums in the list
print(sum(empty_list))


print("\n")

# list comprehention
nums_one = [i for i in range(1, 101)]
print(nums_one)


print("\n")

# =========================
# HOMEWORK
# =========================

# 1. Use range() to print numbers from 1 to 30 using a for loop.
for i in range(1, 31):
    print(i, end=", ")


print("\n")


# 2. Create a list using range() that contains numbers from 1 to 500.
print(list(range(1, 501)))


print("\n")

# 3. Use range() to generate numbers from 1 to 100. Then use: min, max and sum
empt_list = []

for i in range(1, 101):
    empt_list.append(i)

print(empt_list, end=", ")
print("\n")


# use min, max and sum
print(f"empt_list max value --> {max(empt_list)}")
print(f"empt_list min value ---> {min(empt_list)}")
print(f"empt_list sum ---> {sum(empt_list)}")


print("\n")

# 4. Use range() to generate all even numbers from 1 to 50. Store them in a list and print the list.
even_nums_list = []

for i in range(1, 51):
    if i % 2 == 0:
        even_nums_list.append(i)


print(f"even numbers from 1 to 50 ---> {even_nums_list}", end=", ")


print("\n")

# 5. Use range() to generate all odd numbers from 1 to 50. Print each number using a for loop.
for i in range(1, 50, 2):
    print(i, end=", ")


print("\n")


# 6. Create a list of the first 10 square numbers using: a for loop OR list comprehension
sq_nums_ten = []

for i in range(1, 11):
    sq_nums_ten.append(i**2)

print(sq_nums_ten, end=", ")


print("\n")


# 7. Create a list of the first 10 cube numbers using list comprehension. Then print each value using a for loop.
cube_nums_ten = []

for i in range(1, 11):
    cube_nums_ten.append(i**3)


print(f"first 10 cube ---> {cube_nums_ten}")

# print each value using for loop
for i in cube_nums_ten:
    print(i)


print("\n")


# 8. Challenge: Create a list of numbers from 1 to 100. Then create a second list that contains only numbers that are divisible by 3. Print both lists.
one_to_hundred = []
div_by_three = []

# list of numbers from 1 to 100
for i in range(1, 101):
    one_to_hundred.append(i)


# list of numbers that only divisible by 3
for i in range(1, 101):
    if i % 3 == 0:
        div_by_three.append(i)


print(f"one to hundred ---> {one_to_hundred}")
print("\n")
print(f"divisible by 3 ---> {div_by_three}")
