


# problem 1:


student = {
    "name": "Normomin",
    "email": "nor.raxmatov@newuu.uz",
    "age": "20"
}
key = "name"
print(student.get(key, f"there is not {key} in the dictionary."))




# Problem 2:



student = {
    "name": "Normomin",
    "email": "nor.raxmatov@newuu.uz",
    "age": "20"}

key = "age"

if key in student:
    print(f"yes, there is a {key} in the dictionary.")

else:
    print(f"no, there is not a {key} in the dictionary.")    




# Problem 3:




student = {
    "name": "Normomin",
    "email": "nor.raxmatov@newuu.uz",
    "age": "20" }

print(f" the number of keys in the dictionary is {len(student.keys())}")



# Problem 4:




student = {
    "name": "Normomin",
    "email": "nor.raxmatov@newuu.uz",
    "age": "20"}


lists = list(student.keys())

print(f"here is the list that contains the keys of the dictionary: {lists}")



# Problem 5:



student = {
    "name": "Normomin",
    "email": "nor.raxmatov@newuu.uz",
    "age": "20"}


lists = list(student.values())

print(f"here is the list that contains the valuses of the dictionary: {lists}")




# Problem 6:



student = {
    "name1": "Normomin",
    "email1": "nor.raxmatov@newuu.uz",
    "age1": "20"
    }


professor = {
    "name": "Raxmatov",
    "email": "blah-blah@gmail.com",
    "age": "40"
    }

merged_dict = student | professor

print(merged_dict)



# Problem 7:


professor = {
    "name": "Raxmatov",
    "email": "blah-blah@gmail.com",
    "age": "40"
    }
print(f"here is the original dictionary: {professor}")
key = "name"
professor.pop(key)
print(f"here is the new one which is first key removed version: {professor}")



# Problem 8:


professor = {
    "name": "Raxmatov",
    "email": "blah-blah@gmail.com",
    "age": "40"
    }
professor.clear()
print(f"here is the new empty dictionar: {professor}")s


# Problem 9:


dictionary = dict()

if dictionary:
    print("elements exist in the dictionary.")

else:
    print("dictionary is empty.")



# Problem 10:


student = {
    "name": "Normomin",
    "email": "nor.raxmatov@newuu.uz",
    "age": "20"
    }
key = input("enter your key: ")
if key in student:
    print(f"here is your key and value pair: '{key}': '{student[key]}'")
else:
    print(f"such a key {key} does not exist in the dictionary {student}")   


# Problem 11:


student = {
    "name": "Normomin",
    "university": "NewUU"
}

student.update({"age": 20})

print(f"here is the updated dictionary: {student}")



# Problem 12:


grades = {"ali": "A", "vali": "B", "sardor": "A", "aziz": "C"}
target_val = "A"
count_val = list(grades.values()).count(target_val)
print(count_val)


# Problem 13:


d = {"a": 1, "b": 2, "c": 3}
inverted = {}
for k, v in d.items():
    inverted[v] = k
print(inverted)


# Problem 14:


scores = {"ali": 90, "vali": 80, "malika": 90, "jasur": 70}
target_score = 90
keys_with_val = []
for k, v in scores.items():
    if v == target_score:
        keys_with_val.append(k)
print(keys_with_val)


# Problem 15:


keys = ["name", "email", "age"]
vals = ["Normomin", "nor.raxmatov@newuu.uz", "20"]
paired = dict(zip(keys, vals))
print(paired)


# Problem 16:


data = {
    "student": {"name": "Normomin", "age": 20},
    "course": "Python",
}
has_nested = any(isinstance(v, dict) for v in data.values())
print(has_nested)


# Problem 17:


users = {
    "student": {"name": "Normomin", "age": "20"},
    "professor": {"name": "Raxmatov", "age": "40"},
}
nested_val = users.get("professor", {}).get("name")
print(nested_val)


# Problem 18:


defaults = {"theme": "dark", "lang": "en"}
print(defaults.get("font", "Arial"))


# Problem 19:

items_dict = {"a": 1, "b": 2, "c": 1, "d": 3, "e": 2}
unique_count = len(set(items_dict.values()))
print(unique_count)


# Problem 20:

unsorted_d = {"c": 3, "a": 1, "b": 2}
sorted_by_key = dict(sorted(unsorted_d.items()))
print(sorted_by_key)


# Problem 21:


prices = {"apple": 12, "banana": 5, "cherry": 20}
sorted_by_val = dict(sorted(prices.items(), key=lambda x: x[1]))
print(sorted_by_val)


# Problem 22:

ages = {"ali": 17, "vali": 22, "sardor": 19, "aziz": 15}
adults = {k: v for k, v in ages.items() if v >= 18}
print(adults)


# Problem 23:

d1 = {"name": "Normomin", "age": 20}
d2 = {"age": 40, "city": "Tashkent"}
common = d1.keys() & d2.keys()
print(bool(common), common)


# Problem 24:

pair_tuple = (("name", "Normomin"), ("age", "20"), ("role", "student"))
from_tuple = dict(pair_tuple)
print(from_tuple)


# Problem 25:


student = {"name": "Normomin", "email": "nor.raxmatov@newuu.uz", "age": "20"}
first_pair = next(iter(student.items()), None)
print(first_pair)
