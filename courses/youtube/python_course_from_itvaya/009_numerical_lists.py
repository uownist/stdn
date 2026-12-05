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
