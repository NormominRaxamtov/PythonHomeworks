# Problem 1:


# elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)
# number = elements.count(4)

# print(f"Occurence of 4 is {number} times. ")



# Problem 2:


# elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)
# maxx = max(elements)


# print(f"the largest element is {maxx} in the tuple.")


# Problem 3:


# elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)

# minn = min(elements)


# print(f" the smallest element is {minn} in the tuple.")



# Problem 4:


# elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)
# target = 5
# if target in elements:
#     print(f"{target} is present in the tuple.")
# else:
#     print(f"{target} is not present in the tuple.")    


# Problem 5:


# elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)

# if elements:
#     print(f"First element of a tuple is {elements[0]}")
# else:
#     print("the tuple is empty.")    



# Problem 6"


# elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)

# if elements:
#     print(f"Last element of a tuple is {elements[-1]}")
# else:
#     print("the tuple is empty.")    




# Problem 7:


# elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)

# total = len(elements)

# print(f"the total elements is {total}")



# Problem 8:


# elements = (1, 2, 3, 4, 5, 6, 7, 8, 9)
# new_tuple = (elements[:3])
# print(f"here is the original tuple {elements}")
# print(f"here is the new tuple {new_tuple}")




# Problem 9:


# elements1 = (1, 2, 3, 4, 5, 6, 7, 8, 9)  
# elements2 = ("my", "name", "is", "norm")

# new_tuple = elements1 + elements2

# print(f"here is the new tuple {new_tuple}")



# Problem 10:


# elements = (1, 2, 3, 4, 5, 6, 7, 8, 9) 
# if not elements:
#     print("Tuple is empty.")
# else:
#     print("Tuple is not empty.")



# Problem 11:


# elements = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9) 
# n = 0
# target = 4
# for i in elements:
#     if target not in elements[n:]:
#         break
#     i = elements.index(target, n)
#     print(f"indices of the 4 is {i} in the tuple")
#     n = i + 1



# Problem 12:


# elements = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22) 

# new_tuple = sorted(set(elements))
# largest2 = new_tuple[-2]

# print(f"the second largest element is {largest2}")



# Problem 13:



# elements = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22) 

# new_tuple = sorted(set(elements))
# smallest2 = new_tuple[1]

# print(f"the second largest element is {smallest2}")



# Problem 14:


# t = input("enter some element for tuple: ")

# single_tuple = (t,)

# print(f"here is the single element tuple: {single_tuple}")
# print(type(single_tuple))



# Problem 15:


# list_ = [1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22]

# tuple_ = tuple(list_)

# print(f"here is the list: {list_}")
# print(f"here is the tuple: {tuple_}")



# Problem 16:


# tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)
# sorted_tuple = tuple(sorted(tuple_))

# if tuple_ == sorted_tuple:
#     print("Yes, tuple is sorted")

# else:
#     print("No, tuple isnt sorted.")    



# Problem 17:


# tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)

# sub = tuple_[5:12]

# maxx = max(sub)
# print(f"here is the original tuple {tuple_}")
# print(f"here is the subtuple: {sub}")
# print(f"here is the largest element in subtuple: {maxx}")



# Problem 18:


# tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)

# sub = tuple_[5:12]

# minn = min(sub)
# print(f"here is the original tuple {tuple_}")
# print(f"here is the subtuple: {sub}")
# print(f"here is the smallest element in subtuple: {minn}")




# Problem 19:


# tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)
# target = 3
# if target in tuple_:
#     listt = list(tuple_)
#     listt.remove(target)

# new_tuple = tuple(listt)
# print(f"here is the new tuple: {new_tuple}")



# Problem 20:



# tuple_ = (1, 2, 3, 4, 5, 4, 6, 7, 8, 9, 3, 5, 7, 11, 22)

# sub1 = tuple_[0:4]
# sub2 = tuple_[4:8]
# sub3 = tuple_[8:12]

# print(sub1, sub2, sub3)





# Problem 21:


# t = ("my", "name", "is", "norm")
# tt = []
# number = int(input("enter the number: "))
# for i in t:
#     for item in range(number):
#         tt.append(i)

# tuplee = tuple(tt)

# print(tuplee)        



# Problem 22:


# listt = []
# start = 1
# for i in range(10):
#     listt.append(start)
#     start = start + 1
# t = tuple(listt)    
# print(t)



# Problem 23:


# t = ("my", "name", "is", "norm")

# listt = list(t)

# reverse = listt[::-1]

# t_again = tuple(reverse)

# print(f"here is the reverse version of tuple: {t_again}")   



# Problem 24:


# t = ("my", "name", "is", "norm")
# back = t[::-1]
# if t == back:
#     print("yes, this tuple is Palindrome.")
# else:
#     print("no, this tuple is not Palindrome.")



# Problem 25:


# tuple_ = (3, 1, 2, 3, 4, 2, 1, 5)

# unique_list = []

# for item in tuple_:
#     if item not in unique_list:
#         unique_list.append(item)

# unique_tuple = tuple(unique_list)
# print(unique_tuple)

