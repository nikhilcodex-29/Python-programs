# very easy questions
# print(5 + 3)

# print("Hi"*3)

# x = 10
# print(x)

# arr = [1,2]
# print(arr)

# print(len("abc"))

# Easy Questions
# arr = [1,2,3]
# arr.append(4)
# print(arr)

# for i in range(3):
#     print(i)

# s = "hello"
# print(s[1])

# arr = [10, 5, 20]
# print(max(arr))

# a = [1, 2, 2]
# print(set(a))

# Easy - Hard  Questions
# arr = [1,2,3]
# arr.append([4,5])
# print(len(arr))

# x = [1,2]
# y = x
# y.append(3)
# print(x)

# print("abc"[::-1])

# for i in range(1,4):
#     print(i)

# a = [1,2,3]
# print(a[0:2])

# Level:2A
# 1.Reverse string
# word = input("Enter a string")
# rev = word[::-1]
# print("reversed string: ", rev)

# 2. Count vowels
# text = input("Enter a string")
# count = 0
# for ch in text:
#     if ch in "aeiouAEIOU":
#         count+=1
# print("Number of vowels: ", count)

# 3. largest number
# arr = [10, 5, 25, 3]
# largest = arr[0]
# for n in arr:
#     if n > largest:
#         largest = n
# print("Largest", largest)

# 4. sum of list
# num = [1,2,3,4]
# total = 0
# for n in num:
#     total+=n
# print("Sum: ", total)

# arr = [1,1,2,3,3]
# unique=[]
# for n in arr:
#     if n not in unique:
#         unique.append(n)
# print("Without duplicates", unique)

# Level 2B:(OOP - Important)
# class Student:
#     def __init__(self, name):
#         self.name = name
#     def display(self):
#         print(self.name)
    
# # create object
# s1 = Student("Nikhil")
# s1.display()


# Exercise 1
# 1. radius of circle
# radius = int(input("Enter the radius of circle: "))
# area = 3.14 * radius * radius
# print("Area of circle: ", area)

#  2.Operations between two variables
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# # Calculations
# sum_val= a + b
# diff = a - b
# prod = a * b

# # checking division by zero
# if b!=0:
#     quotient = a / b
#     remainder = a % b
# else:
#     quotient = "Undefined"
#     remainder = "Undefined"
# print("Sum =", sum_val)
# print("Difference =", diff)
# print("Product =", prod)
# print("Quotient =", quotient)
# print("Remainder =", remainder)

#3. calculator program
# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# op = input("Enter operation(+,-,*,/): ")

# if op == '+':
#     print("Result =", a + b)
# elif op == '-':
#     print("Result =", a - b)
# elif op == '*':
#     print("Result =", a * b)
# elif op == '/':
#     if b!=0:
#         print("Result =", a / b)
#     else:
#         print("Error: Division by zero")
# else:
#     print("Invalid operation: ")

# 4. area & perimeter of rectangle
# l = int(input("Enter length of the rectangle: "))
# b = int(input("Enter breadth of the rectangle: "))

# area = l * b
# perimeter = 2*(l + b)
# print("Area of rectangle: ", area)
# print("Perimeter of the rectangle: ", perimeter)

# 5. check positive or negative
# a = int(input("Enter a integer: "))

# if a > 0:
#     print("positive")
# elif a < 0:
#     print("negative")
# else:
#     print("zero")

# 6.displaying inequalities
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# if a > b:
#     print("a > b")
# elif a < b:
#     print("a < b")
# else:
#     print("a = b")

# 7.Maximum of three numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# maximum = max(a,b,c)
# print("Maximum: ", maximum)

# 8.sum of digits
# n = int(input("Enter a number"))
# d1 = n % 10
# d2 =( n //10) % 10
# d3 = n // 100
# sum_digit = d1 + d2 + d3

# print("Sum of digits: ", sum_digit)

# 12. absolute value
# n = int(input("Enter a number: "))

# result = abs(n)
# print("Absolute value =", result)

# 13.Divisiblity by 17
# n = int(input("Enter a number: "))
# if n % 17 == 0:
#     print("Divisible by 17")
# else:
#     print("Not Divisible by 17: ")

# 14. grade point
# grade = input("Enter grade(S/A/B/C/D/E): ")

# grade = grade . upper()

# if grade == 'S':
#     print("Grade Point = 10")
# elif grade == 'A':
#     print("Grade Point = 9")
# elif grade == 'B':
#     print("Grade Point = 8")
# elif grade == 'C':
#     print("Grade Point = 7")
# elif grade == 'D':
#     print("Grade Point = 6")
# elif grade == 'E':
#     print("Grade Point = 4")
# else:
#     print("Invalid Grade")

# 15. Menu driven program
# print("1. Check Balance")
# print("2. View Offers")
# print("3.Special Recharge")
# print("Enter 0 to exit")

# choice = int(input("Enter your choice: "))

# if choice == 1:
#     print("Your balance is Rs.570")
# elif choice == 2:
#     print("Offer: Get 1GB Data Free")
# elif choice == 3:
#     print("Recharge Successful")
# elif choice == 0:
#     print("Exiting...")
# else:
#     print("Invalid choice")


# 17.sum of distances  between the characters
# s1 = input("Enter first word: ")
# s2 = input("Enter second word: ")
# total = 0
# for i in range(5):
#     total += abs(ord(s1[i])- ord(s2[i]))
# print("Sum of distances =", total)

# 18. captial letters
# word = input("Enter 2-letter word: ")
# word = word.upper()
# print("Output", word)

# 19.small letters
# word = input("Enter 2-letter word: ")
# word = word . lower()
# print("Output: ", word)

# 20.alpha-numeric character
# ch = input("Enter character: ")

# if ch.isalnum():
#     print("Closest character: ", ch)
# else:
#     ascii_val = ord(ch)
#     candidates =[ ]
#     for i in range(ord('0'), ord('9')+1):
#         candidates.append(chr(i))
#     for i in range(ord('A'), ord('Z')+1):
#         candidates.append(chr(i))
#     for i in range(ord('a'), ord('z')+1):
#         closest = candidates[0]
#         min_diff = abs(ascii_val - ord(closest))
#     for c in candidates:
#         diff = abs(ascii_val - ord(c))
#         if diff < min_diff:
#             min_diff = diff
#             closest = c
#     print("Closest character: ", closest)

# Exercise 2
# 1. swap using bitwise operators
# a = int(input("Enter a: "))
# b = int(input("Enter b: "))

# a = a ^ b
# b = a ^ b
# c = a ^ b
# print("After swapping: ")
# print("a = ", a)
# print("b = ", b)         

# 2.checking 0
# n = int(input("Enter a number: "))

# if n % 10 == 0:
#     print("Last digit is 0")
# else:
#     print("Last digit is not 0")

# 3. checkin divisible by 4
# n = int(input("Enter a number: "))

# if (n % 3) == 0:
#     print("Divisible by 4")
# else:
#     print("Not divisible by 4")

# 4.prints remainder
# n = int(input("Enter a number: "))
# print("Remainder =", n % 3)

# 5.operations
# n1 = int(input("Enter n1: "))
# op1 = input("Enter operator(+,-,*)")
# n2 = int(input("Enter n2: "))
# op2 = input("Enter operator(+,-,*)")
# n3 = int(input("Enter n3: "))
# if op1 == '+':
#     result = n1 + n2
# elif op1 == '-':
#     result = n1 - n2
# elif op1 == '*':
#     result = n1 * n2

# if op2 == '+':
#     result+=n3
# elif op2 == '-':
#     result-=n3
# elif op2 == '*':
#     result*=n3
# print("Result =", result)

# 7. LCM
# import math
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# lcm = (a * b) // math.gcd(a, b)

# if lcm == a or lcm == b:
#     print("LCM is equal to one of the number")
# else:
#     print("LCM is not equal to one of the number")

# 8.uppercase
# word = input("Enter a word: ")
# result = ""
# for ch in word:
#     result += chr(ord(ch) ^ 32)
# print("Output =", result)

# 9.Profit or Loss
# cp = float(input("Enter Cost Price: "))
# sp = float(input("Enter Selling Price: "))
# if sp > cp:
#     print("Profit =", sp - cp)
# elif cp > sp:
#     print("Loss =", cp - sp)
# else:
#     print("No profit No loss")

# 10. Leap Year
# year = int(input("Enter year: "))
# if(year % 4 == 0 and year % 100 != 0)or(year%400 == 0):
#     print("Leap Year")
# else:
#     print("Not leap year")

# 11.Day of the Week
# from datetime import datetime
# date = input("Enter date (DDMMYYYY): ")
# day = int(date[:2])
# month = int (date [2:4])
# year = int(date[4:])
# d = datetime(year, month, day)
# print(d.strftime("%A"))

# 12. Area and Perimeter of Rectangle
# l = float(input("Enter length of rectangle: "))
# b = float(input("Enter breadth of rectangle: "))

# area = l * b
# perimeter = 2 *(l + b)

# print("Area  =", area)
# print("Perimeter =", perimeter)

# if area > perimeter:
#     print("Area is greater than perimeter")
# else:
#     print("Perimeter is greater than Area")

# 13.collinear points
# x1, y1 = map(int, input("Enter x1 y1: ").split())
# x2, y2 = map(int, input("Enter x2 y2: ").split())
# x3, y3 = map(int, input("Enter x3 y3: ").split())

# if x1 *(y2 - y3) + x2 *(y3 - y1) + x3 *(y1 - y2) == 0:
#     print("Points are Collinear")
# else:
#     print("Points are not Collinear")

# 14.Point inside/on/outside
# cx , cy = map(float, input("ENter center(cx cy): ").split())
# r = float(input("Enter radius: "))
# px , py = map(float, input("Enter point(px py): ").split())
# dist_sq =(px - cx)**2 + (py - cy)**2
# r_sq = r**2

# if dist_sq < r_sq:
#     print("Point lies inside")
# elif dist_sq == r_sq:
#     print("Point is on circle")
# else:
#     print("Point is outside the circle")

#15. Quadrant of a point
# x , y = map(int, input("Enter point(x y): ").split())
# if x == 0 and y == 0:
#     print("Origin")
# elif x == 0:
#     print("On Y-axis")
# elif y == 0:
#     print("On X-axis")
# elif x > 0 and y > 0:
#     print("Quadrant:1")
# elif x < 0 and y > 0:
#     print("Quadrant:2")
# elif x > 0 and y < 0:
#     print("Quadrant:3")
# else:
#     print("Quadrant:4")

# 16.Insurance Premium
# health = input("Enter health(Excellent/Poor):  ")
# age = int(input("Enter age: "))
# location = input("Enter location(City/Village): ")
# gender = input("Enter gender(Male/Female): ")
# amount = float(input("Enter policy amount: "))
# if age < 25 or age > 65:
#     print("Person is not Eligible for insurance")
# else:
#     if(health == "Excellent" and 25 <=age<=35 and location == "City" and gender == "Male"):
#         max_amt = 200000
#         premium = 4000
#     elif(health == "Excellent" and 25 <= age <= 35 and location == "City" and gender == "Female"):
#         max_amt = 150000
#         premium = 3000
#     elif(health == "Poor" and 25 <= age <= 35 and location == "village" and gender == "Male"):
#         max_amt = 100000
#         premium = 6000
#     else:
#         max_amt = 125000
#         premium = 5000
#     if amount > max_amt:
#         print("Policy amount exceeds limit")
#     else:
#         final_premium = (premium * amount) / max_amt
#         print("Premium to be paid =", final_premium)

# 17.Grading of a steel
# hardness = int(input("Enter hardness: "))
# Carbon = float(input("Enter carbon content: "))
# tensile = int(input("Enter tensile strength: "))

# c1 = hardness > 50
# c2 = Carbon < 0.7
# c3 = tensile > 5600

# if c1 and c2 and c3:
#     print("Grade = 10")
# elif c1 and c2:
#     print("Grade = 9")
# elif c2 and c3:
#     print("Grade = 8")
# elif c1 and c3:
#     print("Grade = 7")
# elif c1 or c2 or c3:
#     print("Grade = 6")
# else:
#     print("Grade = 5")

# 18.Library fine
# days = int(input("Enter late days: "))
# if days > 30:
#     print("Membership cancel")
# elif days <=5:
#     print("Fine =", days * 0.5)
# elif days <= 10:
#     print("Fine =", days * 1)
# else:
#     print("Fine =", days * 5)

# 19.Worker Efficiency
# time = float(input("Enter time: "))
# if time <= 2:
#     print("Highly Efficient")
# elif time <= 4:
#     print("Improve speed")
# elif time <= 6:
#     print("Needs Training")
# else:
#     print("Leave Job")

