

# Problem 1:


# a = {1, 2, 3, 4}
# b = {4, 5, 6, 7}

# print(a | b)


# Problem 2:


# a = {1, 2, 3, 4}
# b = {4, 5, 6, 7}


# print(a & b)


# Problem 3:


# a = {1, 2, 3, 4}
# b = {4, 5, 6, 7}


# print(a - b)



# Problem 4:


# a = {5, 6}
# b = {4, 5, 6, 7}

# if a.issubset(b):
#     print(f"{a} is the subset of {b}")

# else:
#     print(f"{a} is not the sebset of {b}")    



# Problem 5:


# set_ = {1, 2, 3, 4}
# element = 3

# if element in set_:
#     print("yes, element is present in the set.")

# else:
#     print("no, element is not present in the set.")    



# Problem 6:


# sett = len({1, 2, 3, 4, 1, 3})

# print(f"here is the number of unique elements in set: {sett}")




# Problem 7:



# listt = [1, 2, 3, 4, 1, 3]

# sett = set(listt)

# print(f"here is the set: {sett}")



# Problem 8:


# sett = {1, 2, 3, 4, 1, 3}

# element = 3

# sett.remove(element)

# print(f"here is the set that {element} removed version: {sett} ")



# Problem 9:


# sett = {1, 2, 3, 4, 1, 3}

# sett.clear()

# print(f"here is the new empty set: {sett}")



# Problem 10:


# sett = {1, 2, 3, 4, 1, 3}

# if bool(sett):
#     print("no, set is not empty")

# else:
#     print("yes, set is empty.")



# Problem 11:


# a = {1, 2, 3, 4}
# b = {4, 5, 6, 7}

# sett = set()

# sett.update(a - b)
# sett.update(b - a)

# print(f"here is the updated set: {sett}")
# print(f" OR {a ^ b}")



# Problem 12:


# sett = {1, 2, 3, 4}

# element = 8

# if element in sett:
#     print("element is already present in the set")

# else:
#     sett.add(element)
#     print(f"here is the new set: {sett}")



# Problem 13:


# sett = {1, 2, 3, 4, 8}

# print(f"here is the arbitary element from the set: {sett.pop()}")
# print(f"here is the updated set : {sett}")



# Problem 14:



# sett = {1, 2, 3, 4, 8}

# print(f"here is the largest element in the set: {max(sett)}")



# Problem 15:



# sett = {1, 2, 3, 4, 8}

# print(f"here is the smallest element in the set: {min(sett)}")



# Problem 16:


# sett = {1, 2, 3, 4, 5, 6, 7, 8, 9}

# new_set = set()

# for i in sett:
#     if i%2 == 0:
#         new_set.add(i)
# print(f"here is the set that only contains even numbers: {new_set}")



# Problem 17:


# sett = {1, 2, 3, 4, 5, 6, 7, 8, 9}

# new_set = set()

# for i in sett:
#     if i%2 != 0:
#         new_set.add(i)
# print(f"here is the set that only contains odd numbers: {new_set}")



# Problem 18:


# sett = {1, 2, 4, 2, 9, 7, 5, 8, 6, 3}

# sorted_set = sorted(sett)

# print(f"here is the sorted set: {sorted_set}")



# Problem 19:



# a = [1, 2, 3, 4]
# b = [4, 5, 6, 7]

# new_set = set(a) | set(b)

# print(f"here is the new merged set: {new_set}")



# Problem 20:



# a = {1, 2, 3, 4}
# b = {5, 6, 7}

# if len(a & b) == 0:
#     print("no, they have no elements in common.")

# else:
#     print("yes, they have elements in common.")




# Problem 21:


# listt = [1, 2, 4, 2, 9, 7, 5, 8, 6, 3, 4, 9, 7]

# transform_set = set(listt)

# then_back_to_list = list(transform_set)

# print(f"here is the final list: {then_back_to_list}")



# Problem 22:


# listt = [1, 2, 4, 2, 9, 7, 5, 8, 6, 3, 4, 9, 7]

# t_set = set(listt)

# print(f"number of elements in the list: {len(t_set)}")




# Problem 23:

# import random

# rand_set = set()
# for i in range(10):
#     rand_set.add(random.randint(1, 20))

# print(f"here is the random set: {rand_set}")
