# Problem 1

# list = ["I", "want", "to", "be", "a", "AI", "Agent", "and", "I", "am", "trying", "to", "become", "one"]
# you_want = input("enter your txt: ")
# how_many = list.count(you_want)
# print(f"'{you_want}' appears {how_many} times in the list")



# Problem 2

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(f"The total is: {sum(numbers)}")



# Problem 3

# diff_numbers = [1, 45, 3, 5, 75, 9, 10, 14, 99, 12, 34, 111]

# print(f"maksimum number is {max(diff_numbers)}")



# Problem 4

# diff_numbers = [1, 45, 3, 5, 75, 9, 10, 14, 99, 12, 34, 111]

# print(f"minimum number is {min(diff_numbers)}")





# Problem 5

# num_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# element = int(input("Enter a number to check if it is in the list: "))

# print(element in num_list)




# Problem 6

# list = []

# print(list[0] if list else "The list is empty")





# Problem 7

# list = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# print(f"last element is {list[-1]}" if list else "The list is empty")



# Problem 8

# list = [1, 2, 3, 4, 5, 6, 7, 8]

# print(f"first three elements of list is {list[:3]}")




# Problem 9

# list = [1, 2, 3, 4, 5, 6, 7, 8]

# list.reverse()

# print(list)




# Problem 10

# mix_list = [34,56,1,6,34,8,99,21, 0.1, -1, -5, 743]

# mix_list.sort()

# print(mix_list)




# Problem 11:

# numberz = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]

# unique_list = list(set(numberz))

# print(unique_list)




# Problem 12:

# original_list = ["name", 123, 321, "email", 999]
# original_list.insert(3, "i am new element")


# print(original_list)



# Problem 13:


# Problem 13

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
# target = int(input("Enter a number to find its index: "))

# if target in numbers:
#     index = numbers.index(target)
#     print(f"The index of {target} is: {index}")
# else:
#     print(f"{target} is not found in the list.")




# Problem 14:

# list1 = input(f" enter any list: ")
# make_list = list(list1.strip())

# if bool(make_list):
#     print(make_list)
# else: 
#     print("list is empty.")    


# Problem 15:

# list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
# updated_list = []
# for x in list:
#     if x%2 == 0:
#         updated_list.append(x)
# updated_list.sort()
# even = len(updated_list)
# print(f"Number of even intagers is {even} in the list.")




# Problem 16:

# list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

# updated_list = []

# for x in list:
#     if x%2 != 0:
#         updated_list.append(x)
# odd = len(updated_list)
# print(f"Number of odd intagers is {odd} in the list.")




# Problem 17:

# list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# list2 = ["my", "name", "is", "norm"]

# list1.extend(list2)

# print(list1)




# Problem 18:


# listF = [1, 2, 3, 4, 5, 6, 7, 8, 9, 'my', 'name', 'is', "norm"]
# sublist = [3, 5, 7, 9, "name", "norm"]
# check = []
# for i in listF:
#     for x in sublist:
#         if x == i:
#          check.append(i)
# if check == sublist:
#     print(f"Yes, listF contains sublist.")
# else:
#     print(f"No, listF dont contain sublist.")





# Problem 19:


# list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 'my', 'name', 'is', "norm"]

# list1[0] = 22

# print(list1)



# Problem 20:


# list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 'my', 'name', 'is', "norm"]

# list1.sort(key = lambda x: len(str(x)))
# if len(list1[-1]) == len(list1[-2]):
#     print(f"the second largest element is: '{list1[-2]}' OR '{list1[-1]}'")
# else:
#     print(f"the second largest element is: '{list1[-2]}'")    



# Problem 21:


# list1 = ['my', 'name', 'is', "norm"]

# list1.sort(key = lambda x: len(x))

# if len(list1[0]) == len(list1[1]):
#     print(f"the second largest element is: '{list1[0]}' OR '{list1[1]}'")
# else:
#     print(f"the second largest element is: '{list1[1]}'") 




# Problem 22:


# list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
# new_list = []
# for i in list1:
#     if int(i)%2 == 0:
#         new_list.append(i)
#         new_list.sort()
# print(f"here is the list of even integers in the original list {new_list}")



# Problem 23:


# list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
# new_list = []
# for i in list1:
#     if int(i)%2 != 0:
#         new_list.append(i)
#         new_list.sort()
# print(f"here is the list of odd integers in the original list {new_list}")



# Problem 24:


# list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]

# print(len(list1))



# Problem 25:

# list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
# new_list = list1.copy()

# print(f"here is the copy of original list: {new_list}")
# print(f"id of original list: {id(list1)}")
# print(f"id of copied list: {id(new_list)}")



# Problem 26:

# list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
# n1 = int(len(list1)/2)
# n2 = int(len(list1)/2 + 1)

# if len(list1) % 2 == 0:
#     print(f"here is the middle elements of the list: {list1[n1]} and {list1[n2]}")

# else:
#     print(f"here is the middle element of the list: {list1[n2]}")


 
# Problem 27:


# Problem 27

# numbers = [10, 50, 25, 80, 5, 40, 15]
# start_index = 1
# end_index = 5

# sublist = numbers[start_index:end_index]

# if sublist:
#     max_value = max(sublist)
#     print(f"Sublist: {sublist}")
#     print(f"Maximum element of sublist: {max_value}")
# else:
#     print("The specified sublist is empty.")





# Problem 28:



# numbers = [10, 50, 25, 80, 5, 40, 15]

# sublist = numbers[1:5]

# max_value = min(sublist)

# print(f"here is the min in the sublist: {max_value}")








# Problem 29:


# list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
# print("Here is the original list: ", list1)

# removed = int(input("which element do you want to remove: "))


# if removed in list1:
#     list1.remove(list1[list1.index(removed)])
#     print(f"here is your new list: {list1}")

# else:
#     print(f"'{removed}' is not in the list.") 



# Problem 30:


# list1 = [1, 3, 5, 7, 12, 34, 56, 78, 90, 91, 3, 12, 101, 0, 34, 0.1]
# copied_list = list1.copy()
# copied_list.sort()

# print(f" here is the original list: {list1}")
# print(f" here is the sorted list: {copied_list}")




# Problem 31:


# list1 = ['my', 'name', 'is', "norm"]
# number = int(input("enter a number: "))
# list1.extend(list1 * (number-1))
# list1.sort()  
# print(f" here is the new list: {list1}")



# Problem 32:


# list1 = ["I", "want", "to", "be", "a", "AI", "Expert"]
# list2 = ["my", "name", "is", "norm"]
# new_list = []
# new_list.extend(list1)
# new_list.extend(list2)
# new_list.sort()

# print(f" here is the first list: {list1}")
# print(f" here is the second list: {list2}")
# print(f" here is the new merged and sorted list: {new_list}")



# Problem 33:


# list1 = ["I", "want", "to", "be", "a", "AI", "Expert"]
# print(f"here is the list: {list1}")
# x = input("enter the indice that you want to know: ")

# print(f"here is the indice of '{x}' : {list1.index(x)}")



# Problem 34:


# list1 = ["I", "want", "to", "be", "a", "AI", "Expert"]
# print(f"here is the original list: {list1}")
# copyy = list1.copy()
# x = int(input("how many times do you want to rotate: "))

# for i in range(x):
#     y = [copyy.pop()]
#     y.extend(copyy)
#     copyy = y

# print(f" here is the one time shifted list: {y}")    





# Problem 35:


# rangee = list(range(1, 11))

# print(rangee)




# Problem 36:


# list1 = [1, 3, -5, 7, 12, -34, 56, 78, -90, 91, 3, 12, -101, 0, 34, 0.1]
# positive = []
# sum = 0
# for i in list1:
#     if i > 0:
#         positive.append(float(i))
# for x in positive:
   
#     sum = sum + x    

# print(f" here is the original list: {list1}")
# print(f" here is the list of positive numbers in list: {positive}")
# print(f" here is sum of the positive numbers in the list: {sum}")     




# Problem 37:


# list1 = [1, 3, -5, 7, 12, -34, 56, 78, -90, 91, 3, 12, -101, 0, 34, 0.1]
# sum = 0
# negative = []
# for i in list1:
#     if i < 0:
#         negative.append(float(i))
#         sum = sum + i

# print(f" here is the original list: {list1}")
# print(f" here is the list of negative numbers in list: {negative}")
# print(f" here is sum of the negative numbers in the list: {sum}")     



# Problem 38:


# list1 = ['my', 'name', 'is', "norm"]
# reverse = list1.copy()
# reverse.reverse()

# if list1 == reverse:
#     print("Yes, this list is palindrome. ")

# else: 
#     print("No, this list is not palindrome. ")    



# Problem 39:


# list1 = [1, 3, -5, 7, 12, -34, 56, 78, -90, 91, 3, 12, -101, 0, 34, 0.1]
# sublist = []
# sublist2 = []
# sublist3 = []
# for i in list1:
#     if i > 0:
#         sublist.append(i)
#     elif i < 0:
#         sublist2.append(i)
# sublist3.append(sublist)
# sublist3.append(sublist2)
# print(f" here is the original list: {list1}")
# print(f" here is the sublist version of original list: {sublist3}")



# Problem 40:


# list1 = [1, 3, -5, 7, 3, 12, -34, 56, 12, 78, -90, 91, -34, 3, 12, -101, 0, 34, 0.1, -101, -91, 78]
# unique = []
# for item in list1:
#     if item not in unique:
#         unique.append(item)
# unique.sort()
# print(f" here is the original list: {list1}")
# print(unique)       


# I just shocked, because I just solved every problems by myself. In some cases, I just unlock my new coding skills(without realizing).