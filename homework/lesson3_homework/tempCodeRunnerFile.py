


# problem 1:


# student = {
#     "name": "Normomin",
#     "email": "nor.raxmatov@newuu.uz",
#     "age": "20"
# }
# key = "name"
# print(student.get(key, f"there is not {key} in the dictionary."))




# Problem 2:



# student = {
#     "name": "Normomin",
#     "email": "nor.raxmatov@newuu.uz",
#     "age": "20"}

# key = "age"

# if key in student:
#     print(f"yes, there is a {key} in the dictionary.")

# else:
#     print(f"no, there is not a {key} in the dictionary.")    




# Problem 3:




# student = {
#     "name": "Normomin",
#     "email": "nor.raxmatov@newuu.uz",
#     "age": "20" }

# print(f" the number of keys in the dictionary is {len(student.keys())}")



# Problem 4:




# student = {
#     "name": "Normomin",
#     "email": "nor.raxmatov@newuu.uz",
#     "age": "20"}


# lists = list(student.keys())

# print(f"here is the list that contains the keys of the dictionary: {lists}")



# Problem 5:



# student = {
#     "name": "Normomin",
#     "email": "nor.raxmatov@newuu.uz",
#     "age": "20"}


# lists = list(student.values())

# print(f"here is the list that contains the valuses of the dictionary: {lists}")




# Problem 6:



# student = {
#     "name1": "Normomin",
#     "email1": "nor.raxmatov@newuu.uz",
#     "age1": "20"
#     }


# professor = {
#     "name": "Raxmatov",
#     "email": "blah-blah@gmail.com",
#     "age": "40"
#     }

# merged_dict = student | professor

# print(merged_dict)



# Problem 7:


professor = {
    "name": "Raxmatov",
    "email": "blah-blah@gmail.com",
    "age": "40"
    }

items = professor.items()
print(items)
lists = list(items)
print(lists)
lists.remove(lists[0])
print(lists)
new_dict = dict(lists)
print(new_dict[1])