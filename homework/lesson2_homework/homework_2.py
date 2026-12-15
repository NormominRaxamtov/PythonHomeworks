# Number Data Type Questions:
# Problem 1:

float = float(input("Put any flaot: "))
print("You entered: ", f"{float:.2f}")


# Problem 2:


number1 = float(input("First number: "))
number2 = float(input("Second number: "))
number3 = float(input("Third number: "))

largest = max(number1, number2, number3)
smallest = min(number1, number2, number3)

print("Largest number is ", largest)
print("Smallest number is ", smallest)



# Problem 3:


kilometer = float(input("Enter any kilometers: "))

meter = kilometer*1_000
centimeter = meter*1_00

print(kilometer, "kilometer is equal to", meter, "meters or", centimeter, "centimeters")


# Problem 4:


number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))

devision = number1 // number2
remainder = number1 % number2

print("Deviosion: ", devision)
print("Remainder: ", remainder)




# Problem 5:


celsi = float(input("enter any celsi: "))

fah = (celsi * 9 / 5) + 32

print(f"{celsi:.2f} Celsius is equal to {fah:.2f} Fahrenheit")






# Problem 6:


number = input("Enter any number: ")

print(f"The last number of your number is {number[-1]}")


# print("-"*12, "OR", "-"*12)


# number = int(input("Enter any number: "))
# last_number = number % 10
# print(f"The last number of your number is {last_number}")




# Problem 7:


print("If your number was even, output will show 'True'. Otherwise it shows 'False'")

number = int(input("Enter any number: "))

even = (number % 2) == 0

print("Result is", even)



# String Questions:
# Problem 1:

name = input("What is your name? ")
year = int(input("What is your year of birth? "))

age = 2026 - year

print(f"You are {name} and you are {age} years old.")


# Problem 2:


txt = 'LMaasleitbtui'

print(txt[::2])
print(txt[1::2])


# Problem 3:


string = input("Enter any string: ")

print("Length of the string:", len(string))
print("Uppercase version of your string is", string.upper())
print("Lowercase version of your string is", string.lower())



# Problem 4:


string = input("Enter any sting and I will tell wheather it is palindrome or not:  ")

print(string == string[::-1])



# Problem 5:


text = input("Enter any text: ")

vowels = sum(map(text.count, "aeiuo"))

only_letters = "".join(filter(str.isalpha, text))
all_letters = len(only_letters)

consonants = all_letters - vowels

print("Number of consenants is", consonants)
print("Number of vowels is", vowels)



# Problem 6:


text = input('enter any text: ')
sub_text = input("enter another text: ")

check = sub_text in text

print(f"the result is {check}")



# Problem 7:


text = input("enter any text: ")

replace_text = input("Enter the word that you want to replace: ")

new_text = input("enter a new word: ")

updated_text = text.replace(replace_text, new_text)

print(f"Here is the updated text: {updated_text}")



# Problem 8:


text = input("enter any text: ")

last_character = text[-1]
first_character = text[0]

print(f"here is the last character of the text: {last_character}")
print(f"here is the first character of the text: {first_character}")


# sooo easyyyy



# Problem 9:


text = input("enter any text: ")

reversed_text = text[::-1]

print(f"here is the reversed version of that text: {reversed_text}")



# Problem 10:


text = input("enter any text: ")

total = "".join(filter(str.isalpha, text))
number_of_words = len(total)
print(f"here is the number of that text: {number_of_words}")



# Problem 11:


text = input("enter any text: ")

if any(char.isdigit() for char in text):
    print("Yes, there is number")             
else: 
    print("No, there is no number")



# Problem 12:


text = input("Enter any words: ")

print(text.replace(" ", " - "))




# Problem 13:


text = input("enter any text: ")

updated_text = text.replace(" ", "")

print(updated_text)




# Problem 14:


text1 = input("enter first text: ")
text2 = input("enter second text: ")

if text1 == text2 :
    print("they are same text")
else: 
    print("they are not same text")    



# Problem 15:

text = input("enter any text: ")

bushliq = ""

seperate_text = text.split()

for word in seperate_text:
    bushliq = bushliq + word[0]

print(f'here is the qisqartirilgan versiyasi: {bushliq.upper()}')    


# text = input("enter anything: ")

# bushliq = "".join(word[0] for word in text.split()).upper()

# print(bushliq)
    

# Problem 16:


text = input("enter anyting: ")
character = input("enter the character what you want to remove: ")

updated_string = text.replace(character, " ")

print(updated_string)



# Problem 17:


text = input("enter any text: ")

all_vowels = "aeiuoAEIUO"

for vowels in all_vowels:

    text = text.replace(vowels, "*")

print(text)




# Problem 18:



text = input("enter the text that you want: ")

char_text = text.split()

print(f"Starts with: \"{char_text[0]}\"")
print(f"Ends with: \"{char_text[-1]}\"")




# Boolen Data Typle Questions: 

# Problem 1:


username = input("Enter your Username: ")
password = input("Enter your Password: ")

if username.strip() != "" and password.strip() != "":
    print("your informations filled successfully")

else: 
    print("error, please type something.")


# Problem 2:


number1 = input("enter first number: ")
number2 = input("enter second number: ")

if number1 == number2:
    print("they are equal.")
else:
    print("no, they are not equal.")



# Problem 3:


number = int(input("enter any number: "))

if number > 0 and number %2 == 0:
    print("this number is positive and even")
else: 
    print("this is not the number that you want.")


# Problem 4:


number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
number3 = int(input("Enter the third number: "))

if number1 != number2 and number1 != number3 and number2 != number3:
    print("these all numbers are different.")
else:
    print("some of these numbers might same.")    



# Problem 5:


text1 = input("enter the first text: ")
text2 = input("enter the second text: ")

len_text1 = len(text1.strip())
len_text2 = len(text2.strip())

if len_text1 == len_text2:
    print("they have the same length.")
else:
    print("they have not the same length")    



# Problem 6:



number = int(input("enter the number: "))

if number % 3 == 0 and number % 5 == 0:
    print("this number can devided by both 3 and 5.")
else:
    print("this number can not devided by both 3 and 5.")    



# Problem 7:



number1 = float(input("enter the first number: "))
number2 = float(input("enter the second number: "))

if (number1 + number2) > 50:
    print("sum of these numbers is greater than 50.")
else:
    print("sum of these numbers is not greater than 50.")



# Problem 8:



number = float(input("enter the number: "))

if number > 10 and number < 20:
    print("this number is between 10 and 20")



