

# List Tasks:
# Problem 1

list = ["I", "want", "to", "be", "a", "AI", "Agent", "and", "I", "am", "trying", "to", "become", "one"]
you_want = input("enter your txt: ")
how_many = list.count(you_want)
print(f"'{you_want}' appears {how_many} times in the list")




# Problem 2

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"The total is: {sum(numbers)}")



# Problem 3

diff_numbers = [1, 45, 3, 5, 75, 9, 10, 14, 99, 12, 34, 111]

print(f"maksimum number is {max(diff_numbers)}")



# Problem 4

diff_numbers = [1, 45, 3, 5, 75, 9, 10, 14, 99, 12, 34, 111]

print(f"minimum number is {min(diff_numbers)}")





# Problem 5

num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
element = int(input("Enter a number to check if it is in the list: "))

print(element in num_list)




# Problem 6

list = []

print(list[0] if list else "The list is empty")





# Problem 7

list = [1, 2, 3, 4, 5, 6, 7, 8, 9]

print(f"last element is {list[-1]}" if list else "The list is empty")



# Problem 8

list = [1, 2, 3, 4, 5, 6, 7, 8]

print(f"first three elements of list is {list[:3]}")




# Problem 9

list = [1, 2, 3, 4, 5, 6, 7, 8]

list.reverse()

print(list)




# Problem 10

mix_list = [34,56,1,6,34,8,99,21, 0.1, -1, -5, 743]

mix_list.sort()

print(mix_list)




# Problem 11:

numberz = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]

unique_list = list(set(numberz))

print(unique_list)




# Problem 12:

original_list = ["name", 123, 321, "email", 999]
original_list.insert(3, "i am new element")


print(original_list)



# Problem 13

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
target = int(input("Enter a number to find its index: "))

if target in numbers:
    index = numbers.index(target)
    print(f"The index of {target} is: {index}")
else:
    print(f"{target} is not found in the list.")




# Problem 14:

list1 = input(f" enter any list: ")
make_list = list(list1.strip())

if bool(make_list):
    print(make_list)
else: 
    print("list is empty.")    


# Problem 15:

list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
updated_list = []
for x in list:
    if x%2 == 0:
        updated_list.append(x)
updated_list.sort()
even = len(updated_list)
print(f"Number of even intagers is {even} in the list.")




# Problem 16:

list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

updated_list = []

for x in list:
    if x%2 != 0:
        updated_list.append(x)
odd = len(updated_list)
print(f"Number of odd intagers is {odd} in the list.")




# Problem 17:

list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
list2 = ["my", "name", "is", "norm"]

list1.extend(list2)

print(list1)




# Problem 18:


listF = [1, 2, 3, 4, 5, 6, 7, 8, 9, 'my', 'name', 'is', "norm"]
sublist = [3, 5, 7, 9, "name", "norm"]
check = []
for i in listF:
    for x in sublist:
        if x == i:
         check.append(i)
if check == sublist:
    print(f"Yes, listF contains sublist.")
else:
    print(f"No, listF dont contain sublist.")





# Problem 19:


list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 'my', 'name', 'is', "norm"]

list1[0] = 22

print(list1)



# Problem 20:


list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 'my', 'name', 'is', "norm"]

list1.sort(key = lambda x: len(str(x)))
if len(list1[-1]) == len(list1[-2]):
    print(f"the second largest element is: '{list1[-2]}' OR '{list1[-1]}'")
else:
    print(f"the second largest element is: '{list1[-2]}'")    



# Problem 21:


list1 = ['my', 'name', 'is', "norm"]

list1.sort(key = lambda x: len(x))

if len(list1[0]) == len(list1[1]):
    print(f"the second largest element is: '{list1[0]}' OR '{list1[1]}'")
else:
    print(f"the second largest element is: '{list1[1]}'") 




# Problem 22:


list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
new_list = []
for i in list1:
    if int(i)%2 == 0:
        new_list.append(i)
        new_list.sort()
print(f"here is the list of even integers in the original list {new_list}")



# Problem 23:


list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
new_list = []
for i in list1:
    if int(i)%2 != 0:
        new_list.append(i)
        new_list.sort()
print(f"here is the list of odd integers in the original list {new_list}")



# Problem 24:


list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]

print(len(list1))



# Problem 25:

list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
new_list = list1.copy()

print(f"here is the copy of original list: {new_list}")
print(f"id of original list: {id(list1)}")
print(f"id of copied list: {id(new_list)}")



# Problem 26:

list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
n1 = int(len(list1)/2)
n2 = int(len(list1)/2 + 1)

if len(list1) % 2 == 0:
    print(f"here is the middle elements of the list: {list1[n1]} and {list1[n2]}")

else:
    print(f"here is the middle element of the list: {list1[n2]}")


 
# Problem 27:



numbers = [10, 50, 25, 80, 5, 40, 15]
start_index = 1
end_index = 5

sublist = numbers[start_index:end_index]

if sublist:
    max_value = max(sublist)
    print(f"Sublist: {sublist}")
    print(f"Maximum element of sublist: {max_value}")
else:
    print("The specified sublist is empty.")





# Problem 28:



numbers = [10, 50, 25, 80, 5, 40, 15]

sublist = numbers[1:5]

max_value = min(sublist)

print(f"here is the min in the sublist: {max_value}")








# Problem 29:


list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
print("Here is the original list: ", list1)

removed = int(input("which element do you want to remove: "))


if removed in list1:
    list1.remove(list1[list1.index(removed)])
    print(f"here is your new list: {list1}")

else:
    print(f"'{removed}' is not in the list.") 



# Problem 30:


list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
copied_list = list1.copy()
copied_list.sort()

print(f" here is the original list: {list1}")
print(f" here is the sorted list: {copied_list}")




# Problem 31:


list1 = ['my', 'name', 'is', "norm"]
number = int(input("enter a number: "))
list1.extend(list1 * (number-1))
list1.sort()  
print(f" here is the new list: {list1}")



# Problem 32:


list1 = ["I", "want", "to", "be", "a", "AI", "Expert"]
list2 = ["my", "name", "is", "norm"]
new_list = []
new_list.extend(list1)
new_list.extend(list2)
new_list.sort()

print(f" here is the first list: {list1}")
print(f" here is the second list: {list2}")
print(f" here is the new merged and sorted list: {new_list}")



# Problem 33:


list1 = ["I", "want", "to", "be", "a", "AI", "Expert"]
print(f"here is the list: {list1}")
x = input("enter the indice that you want to know: ")

print(f"here is the indice of '{x}' : {list1.index(x)}")



# Problem 34:


list1 = ["I", "want", "to", "be", "a", "AI", "Expert"]
print(f"here is the original list: {list1}")
copyy = list1.copy()
x = int(input("how many times do you want to rotate: "))

for i in range(x):
    y = [copyy.pop()]
    y.extend(copyy)
    copyy = y

print(f" here is the one time shifted list: {y}")    





# Problem 35:


rangee = list(range(1, 11))

print(rangee)




# Problem 36:


list1 = [1, 3, -5, 7, 12, -34, 56, 78, -90, 91, 3, 12, -101, 0, 34, 0.1]
positive = []
sum = 0
for i in list1:
    if i > 0:
        positive.append(float(i))
for x in positive:
   
    sum = sum + x    

print(f" here is the original list: {list1}")
print(f" here is the list of positive numbers in list: {positive}")
print(f" here is sum of the positive numbers in the list: {sum}")     




# Problem 37:


list1 = [1, 3, -5, 7, 12, -34, 56, 78, -90, 91, 3, 12, -101, 0, 34, 0.1]
sum = 0
negative = []
for i in list1:
    if i < 0:
        negative.append(float(i))
        sum = sum + i

print(f" here is the original list: {list1}")
print(f" here is the list of negative numbers in list: {negative}")
print(f" here is sum of the negative numbers in the list: {sum}")     



# Problem 38:


list1 = ['my', 'name', 'is', "norm"]
reverse = list1.copy()
reverse.reverse()

if list1 == reverse:
    print("Yes, this list is palindrome. ")

else: 
    print("No, this list is not palindrome. ")    



# Problem 39:


list1 = [1, 3, -5, 7, 12, -34, 56, 78, -90, 91, 3, 12, -101, 0, 34, 0.1]
sublist = []
sublist2 = []
sublist3 = []
for i in list1:
    if i > 0:
        sublist.append(i)
    elif i < 0:
        sublist2.append(i)
sublist3.append(sublist)
sublist3.append(sublist2)
print(f" here is the original list: {list1}")
print(f" here is the sublist version of original list: {sublist3}")



# Problem 40:


list1 = [1, 3, -5, 7, 3, 12, -34, 56, 12, 78, -90, 91, -34, 3, 12, -101, 0, 34, 0.1, -101, -91, 78]
unique = []
for item in list1:
    if item not in unique:
        unique.append(item)
unique.sort()
print(f" here is the original list: {list1}")
print(unique)       


# I just shocked, because I just solved every problems by myself. In some cases, I just unlock my new coding skills(without realizing).





# Tuple Tasks:


# Problem 1:


elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)
number = elements.count(4)

print(f"Occurence of 4 is {number} times. ")



# Problem 2:


elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)
maxx = max(elements)


print(f"the largest element is {maxx} in the tuple.")


# Problem 3:


elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)

minn = min(elements)


print(f" the smallest element is {minn} in the tuple.")



# Problem 4:


elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)
target = 5
if target in elements:
    print(f"{target} is present in the tuple.")
else:
    print(f"{target} is not present in the tuple.")    


# Problem 5:


elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)

if elements:
    print(f"First element of a tuple is {elements[0]}")
else:
    print("the tuple is empty.")    



# Problem 6"


elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)

if elements:
    print(f"Last element of a tuple is {elements[-1]}")
else:
    print("the tuple is empty.")    




# Problem 7:


elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)

total = len(elements)

print(f"the total elements is {total}")



# Problem 8:


elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)
new_tuple = (elements[:3])
print(f"here is the original tuple {elements}")
print(f"here is the new tuple {new_tuple}")




# Problem 9:


elements1 = (1, 2, 3, 4, 5, 6, 7, 8, 9)  
elements2 = ("my", "name", "is", "norm")

new_tuple = elements1 + elements2

print(f"here is the new tuple {new_tuple}")



# Problem 10:


elements = (1, 2, 3, 4, 5, 6, 7, 8, 9) 
if not elements:
    print("Tuple is empty.")
else:
    print("Tuple is not empty.")



# Problem 11:


elements = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9) 
n = 0
target = 4
for i in elements:
    if target not in elements[n:]:
        break
    i = elements.index(target, n)
    print(f"indices of the 4 is {i} in the tuple")
    n = i + 1



# Problem 12:


elements = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22) 

new_tuple = sorted(set(elements))
largest2 = new_tuple[-2]

print(f"the second largest element is {largest2}")



# Problem 13:



elements = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22) 

new_tuple = sorted(set(elements))
smallest2 = new_tuple[1]

print(f"the second largest element is {smallest2}")



# Problem 14:


t = input("enter some element for tuple: ")

single_tuple = (t,)

print(f"here is the single element tuple: {single_tuple}")
print(type(single_tuple))



# Problem 15:


list_ = [1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22]

tuple_ = tuple(list_)

print(f"here is the list: {list_}")
print(f"here is the tuple: {tuple_}")



# Problem 16:


tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)
sorted_tuple = tuple(sorted(tuple_))

if tuple_ == sorted_tuple:
    print("Yes, tuple is sorted")

else:
    print("No, tuple isnt sorted.")    



# Problem 17:


tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)

sub = tuple_[5:12]

maxx = max(sub)
print(f"here is the original tuple {tuple_}")
print(f"here is the subtuple: {sub}")
print(f"here is the largest element in subtuple: {maxx}")



# Problem 18:


tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)

sub = tuple_[5:12]

minn = min(sub)
print(f"here is the original tuple {tuple_}")
print(f"here is the subtuple: {sub}")
print(f"here is the smallest element in subtuple: {minn}")




# Problem 19:


tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)
target = 3
if target in tuple_:
    listt = list(tuple_)
    listt.remove(target)

new_tuple = tuple(listt)
print(f"here is the new tuple: {new_tuple}")



# Problem 20:



tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)

sub1 = tuple_[0:4]
sub2 = tuple_[4:8]
sub3 = tuple_[8:12]

print(sub1, sub2, sub3)





# Problem 21:


t = ("my", "name", "is", "norm")
tt = []
number = int(input("enter the number: "))
for i in t:
    for item in range(number):
        tt.append(i)

tuplee = tuple(tt)

print(tuplee)        



# Problem 22:


listt = []
start = 1
for i in range(10):
    listt.append(start)
    start = start + 1
t = tuple(listt)    
print(t)



# Problem 23:


t = ("my", "name", "is", "norm")

listt = list(t)

reverse = listt[::-1]

t_again = tuple(reverse)

print(f"here is the reverse version of tuple: {t_again}")   



# Problem 24:


t = ("my", "name", "is", "norm")
back = t[::-1]
if t == back:
    print("yes, this tuple is Palindrome.")
else:
    print("no, this tuple is not Palindrome.")



# Problem 25:


tuple_ = (3, 1, 2, 3, 4, 2, 1, 5)

unique_list = []

for item in tuple_:
    if item not in unique_list:
        unique_list.append(item)

unique_tuple = tuple(unique_list)
print(unique_tuple)





# Set Tasks:



# Problem 1:


a = {1, 2, 3, 4}
b = {4, 5, 6, 7}

print(a | b)


# Problem 2:


a = {1, 2, 3, 4}
b = {4, 5, 6, 7}


print(a & b)


# Problem 3:


a = {1, 2, 3, 4}
b = {4, 5, 6, 7}


print(a - b)



# Problem 4:


a = {5, 6}
b = {4, 5, 6, 7}

if a.issubset(b):
    print(f"{a} is the subset of {b}")

else:
    print(f"{a} is not the sebset of {b}")    



# Problem 5:


set_ = {1, 2, 3, 4}
element = 3

if element in set_:
    print("yes, element is present in the set.")

else:
    print("no, element is not present in the set.")    



# Problem 6:


sett = len({1, 2, 3, 4, 1, 3})

print(f"here is the number of unique elements in set: {sett}")




# Problem 7:



listt = [1, 2, 3, 4, 1, 3]

sett = set(listt)

print(f"here is the set: {sett}")



# Problem 8:


sett = {1, 2, 3, 4, 1, 3}

element = 3

sett.remove(element)

print(f"here is the set that {element} removed version: {sett} ")



# Problem 9:


sett = {1, 2, 3, 4, 1, 3}

sett.clear()

print(f"here is the new empty set: {sett}")



# Problem 10:


sett = {1, 2, 3, 4, 1, 3}

if bool(sett):
    print("no, set is not empty")

else:
    print("yes, set is empty.")



# Problem 11:


a = {1, 2, 3, 4}
b = {4, 5, 6, 7}

sett = set()

sett.update(a - b)
sett.update(b - a)

print(f"here is the updated set: {sett}")
print(f" OR {a ^ b}")



# Problem 12:


sett = {1, 2, 3, 4}

element = 8

if element in sett:
    print("element is already present in the set")

else:
    sett.add(element)
    print(f"here is the new set: {sett}")



# Problem 13:


sett = {1, 2, 3, 4, 8}

print(f"here is the arbitary element from the set: {sett.pop()}")
print(f"here is the updated set : {sett}")



# Problem 14:



sett = {1, 2, 3, 4, 8}

print(f"here is the largest element in the set: {max(sett)}")



# Problem 15:



sett = {1, 2, 3, 4, 8}

print(f"here is the smallest element in the set: {min(sett)}")



# Problem 16:


sett = {1, 2, 3, 4, 5, 6, 7, 8, 9}

new_set = set()

for i in sett:
    if i%2 == 0:
        new_set.add(i)
print(f"here is the set that only contains even numbers: {new_set}")



# Problem 17:


sett = {1, 2, 3, 4, 5, 6, 7, 8, 9}

new_set = set()

for i in sett:
    if i%2 != 0:
        new_set.add(i)
print(f"here is the set that only contains odd numbers: {new_set}")



# Problem 18:


sett = {1, 2, 4, 2, 9, 7, 5, 8, 6, 3}

sorted_set = sorted(sett)

print(f"here is the sorted set: {sorted_set}")



# Problem 19:



a = [1, 2, 3, 4]
b = [4, 5, 6, 7]

new_set = set(a) | set(b)

print(f"here is the new merged set: {new_set}")



# Problem 20:



a = {1, 2, 3, 4}
b = {5, 6, 7}

if len(a & b) == 0:
    print("no, they have no elements in common.")

else:
    print("yes, they have elements in common.")




# Problem 21:


listt = [1, 2, 4, 2, 9, 7, 5, 8, 6, 3, 4, 9, 7]

transform_set = set(listt)

then_back_to_list = list(transform_set)

print(f"here is the final list: {then_back_to_list}")



# Problem 22:


listt = [1, 2, 4, 2, 9, 7, 5, 8, 6, 3, 4, 9, 7]

t_set = set(listt)

print(f"number of elements in the list: {len(t_set)}")




# Problem 23:

import random

rand_set = set()
for i in range(10):
    rand_set.add(random.randint(1, 20))

print(f"here is the random set: {rand_set}")




# Dictionary Tasks:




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
