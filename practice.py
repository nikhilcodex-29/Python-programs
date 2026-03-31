# This is a simple Python program that takes two numbers as input from the user, calculates their sum, and prints the result.
# a = int(input("Enter a number:"))
# b = int(input("Enter another number:"))
# sum = a + b
# print("Sum of the two numbers is:", sum)

# 2. take a number and print its square
# num = int(input("Enter a number:"))
# square = num * num
# print("Square of the number is:", square)

# 3. Check if a number is greater than 50
# num = int(input("Enter a number:"))
# if num > 50:
#     print("The number is greater than 50.")
# else:
#     print("The number is not greater than 50.")

#  4. convert temperature from Celsius to Fahrenheit.
# celsius = float(input("Enter temperature in Celsius:"))
# fahrenheit = (celsius * 9/5) + 32
# print("Temperature in Fahrenheit is:", fahrenheit)

# Assignment problem 1
# It takes name and It takes age prints Hello nikhil, you are 18 years old
# name = input("Enter your name:")
# age = int(input("Enter your age:"))
# print(f"Hello {name}, you are {age} years old")

# Part 2: Control Statements
# 1. Print numbers from 1 to 10 using loop
# for i in range(1, 11):
#     print(i)

# 2. Print even numbers from 1 to 20
# for i in range(1, 21):
#     if i % 2 == 0:
#         print(i)

#  3. Multiplication table of 5
# num = 5
# for i in range(1, 11):
#     print(f"5 * {i} = {5 * i}")

# 4. Factorial of a number
# num = int(input("Enter a number :"))
# fact = 1
# for i in range(1, num + 1):
#     fact *= i
# print("Factorial of", num, "is", fact)

# 5. Prime Number check
# num = int(input("Enter a number :"))
# if num <= 1:
#     print("Not Prime")
# else:
#     for i in range(2, num):
#         if num % i == 0:
#             print("Not Prime")
#             break
#     else:
#         print("Prime") 

# reverse a string
# str = input("Enter a string:")
# reverse_str = str[::-1]
# print("Reversed string is:", reverse_str)

# count vowels in a string
# str = input("Enter a string:")
# vowels = 'aeiouAEIOU'
# count = 0
# for char in str:
#     if char in vowels:
#         count += 1
# print("Number of vowels in the string is:", count)

# Find largest number in a list
# numbers = [3, 5, 7, 2, 8]
# largest = numbers[0]
# for num in numbers:
#     if num > largest:
#         largest = num
# print("Largest number in the list is:", largest)    

# remove duplicates from a list
# numbers = [1, 2, 3, 2, 4, 1, 5]
# unique_numbers = []
# for num in numbers:
#     if num not in unique_numbers:
#         unique_numbers.append(num)
# print("List after removing duplicates:", unique_numbers)

# create a dictionary for 3 students and print names
# students = {
#     "student1": "Alice",
#     "student2": "Bob",
#     "student3": "Charlie"
# }
# for student in students:
#     print(students[student])    

# Lists
# nums = [10, 50, 30, 70, 20]

# largest = nums[0]
# for n in nums:
#     if n > largest:
#         largest = n
# print("Largest:", largest)

# 1. sum of all elements 
# num = [10, 20, 30, 40, 50]
# total = 0
# for n in num:
#     total += n
# print("Sum:", total)

# 2. smallest number
# num = [10, 15, 25, 35, 45, 50]

# smallest = num[0]
# for n in num:
#     if n < smallest:
#         smallest = n
# print("smallest:", smallest) 

# count even or odd
# num = [1, 2, 3, 4, 5, 6]
# even = 0
# odd = 0
# for n in num:
#     if n % 2 == 0:
#         even += 1
#     else:
#         odd += 1
# print("Even:", even)
# print("odd:",odd )

# 3.Reverse List
# num = [1, 2, 3, 4]
# rev = []
# for i in range(len(num)-1, -1, -1):
#     rev.append(num[i])
# print("Reversed:", rev)

# 4. Remove duplicates
# num = [1,2,2,3,4,4,5]
# unique=[]
# for n in num:
#     if n not in unique:
#         unique.append(n)
# print("Without duplicates:", unique)

# 1.touple second element
# t = (10, 20, 30)

# print(t[1])

#  remove duplicates using sets
# s = {1, 2, 2, 3, 3, 4, 4, 5, 5}
# print(s)

# student = {
#     "name": "Nikhil",
#     "age" : 18
# }
# student["age"] = 19
# print(student)

# d = {"a":1, "b":2, "c":3}
# print(len(d))

# d = {"a":1, "b":2}
# if "a" in d:
#     print("Key exists")
# else:
#     print("Key not found")


