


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


# professor = {
#     "name": "Raxmatov",
#     "email": "blah-blah@gmail.com",
#     "age": "40"
#     }
# print(f"here is the original dictionary: {professor}")
# key = "name"
# professor.pop(key)
# print(f"here is the new one which is first key removed version: {professor}")



# Problem 8:


# professor = {
#     "name": "Raxmatov",
#     "email": "blah-blah@gmail.com",
#     "age": "40"
#     }
# professor.clear()
# print(f"here is the new empty dictionar: {professor}")s


# Problem 9:


# dictionary = dict()

# if dictionary:
#     print("elements exist in the dictionary.")

# else:
#     print("dictionary is empty.")



# Problem 10:


# student = {
#     "name": "Normomin",
#     "email": "nor.raxmatov@newuu.uz",
#     "age": "20"
#     }
# key = input("enter your key: ")
# if key in student:
#     print(f"here is your key and value pair: '{key}': '{student[key]}'")
# else:
#     print(f"such a key {key} does not exist in the dictionary {student}")   


# Problem 11:


# student = {
#     "name": "Normomin",
#     "university": "NewUU"
# }

# student.update({"age": 20})

# print(f"here is the updated dictionary: {student}")



# Problem 12:




grades = {
    "azizbek": 85,
    "odil": 99,
    "laziz": 74,
    "normomin": 99,
    "shaxrizoda": 99
}
special_value = 99


