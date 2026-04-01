# Bitwise operators

# a = 5
# b = 7
# print(a & b)
# print(a ^ b)
# print(a | b)

# print(bin(a))
# print(oct(a))
# print(hex(a)) 

# even and odd
# a = int(input("Enter an integer :"))
# if a&1 == 0 :
#     print("Number is even :")
# else:
#     print("Number is odd :") 

# # left shift and right shift
# print (a<<1)
# print(a>>1)
# ASCII CODE
# c ="A"
# print(ord(c))
# c1 = "a"
# print(ord(c1))
# print(chr(67))
# print(chr(101))

# XOR operator
# a =7
# b = 9
# a = a ^ b
# b =  a ^ b
# a = a ^ b
# print(a, b)

# # circle
# c1 = float(input("enter c1: "))
# c2 = float(input("enter c2: "))
# r = float(input("enter radius of circle: "))
# x1 = float(input("enter x1: "))
# x2 = float(input("enter x2: "))
# distance = ((c1 - x1) ** 2) + ((c2 - x2) ** 2)

# px = float(input("enter the px value: "))
# py = float(input("enter the py value: "))

# elif px == 0:
#     print("the point lies in the y - axis.")
# elif py == 0:
# print("en")

# hardness = float(input("enter the hardness value"))
# carbon_content= float(input("enter the carbon_content value"))
# tensile_strength= float(input("enter the tensile_strength"))
# if hardness > 50 and carbon_content <0.7 and tensile_strength > 5600:
#     print("Grade = 10")
# elif hardness > 50 and carbon_content < 0.7:
#     print ("Grade = 9")
# elif carbon_content < 0.7 and tensile_strength > 5600:
#     print("Grade = 8")
# elif hardness > 50 and tensile_strength > 5600:
#     print("Grade = 7")
# elif hardness > 50 or carbon_content < 0.7 or tensile_strength > 5600:
#     print("Grade = 6")
# else :
#     print("Grade = 5")


# string
# s = "Audi"
# s1 = "Nibras"
# s2 = "Saranya"
# s3 = s1 + s
# print("CRs of section 4 are :" +s+" " +s1+" " +s2)
# print(s3)

# s = input("enter a string :")
# # syntax of for loop
# # for i in range(0,12): 
# # # (start, ending)
# #    print(s[i])
# #method
# for i in s:
#    print(i, end = ",")

# a = input("enter the number")
# for i in range(1, 20, 2):
#     if i % 2 == 0:
#       print(i, end = " ")
# else:
#     print("odd")

# a = int(input("enter the range :"))
# for i in range(a):
#     if i % 2 == 0 or i % 3 == 0:
#         print(i, end = " ")

# p = 12345
# i = 0
# while i<8:
#     print(i, end = " ")
#     i+=1
# a = int(input("enter an integer : "))
# count = 0
# rem = 0
# while a!= 0:
#   rem = rem + a%10
#   a = a//10
# count+=1
# print("Sum of digits ", rem)
# print("count", count)

# s = "Saiuniversity"
# v_count = 0
# c_count = 0
# for i in s:
#     if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u':
#         v_count += 1
#     else:
#         c_count += 1
#         print("Vowels count = ", v_count)
#         print("Consonant count =", c_count)
   

# #convert the string to uppercase
# # s[0] = "P" immutable
# # print(s[0])
# s = "programmingINPYTHON"
# s1 = ""
# for i in s:
#     if ord(i) >= ord("a") and ord(i) <= ord("z"):
#         s1+=chr(ord(i) - 32)
#     else:
#         s1+=i
#         print(f"string in uppercase = {s1}")
    

# to check whether particular character is present in string or not
# s1 = input ("Enter a string")
# c = input ("Enter a character ")
# found = 0
# ch = i
# for ch in s1:
#     if i == c:
#         print(f"{c} is in s1")
#         # found = 1
#         break
#     if found == 0:
#         print(f"{c} is not in s1")

# s = "Saiuniversity"
# c = input("Enter a character :")
# sub_string = input("Enter a substring ")
# if sub_string in s:
#     print("Present")
# else:
#     print("Absent")

# num =int( input("Enter the number"))
# rem =0
# sum = 0
# while num != 0:
#     rem = num %10
#     sum = sum + rem * rem
#     num = num//10
#     print("sum of squares of digits is : ", sum)

# infinite while loop
# a = 0
# while a == 0:
#     k = int(input("Enter 1 to stop"))
#     if k == 1:
#         break
#     else:
#         continue

# a = int(input("Enter an integer 1"))
# b = int (input("Enter an integer 2"))

# try:
#    print(a / b)

# except ZeroDivisionError:
#    print("Ok but we can continue")
# print("Program ends ")

# s = "sai"
# for i in range( 0, 9):
#   try:
#       print(s[i])
#   except IndexError:
#      continue

# a = 0
# while  a < 100:
#     inp = int(input("enter a number: "))
#     a += inp
#     print(a)
#     print("the last value: ", a)

# syntax of function in python
 
# def greet():
#     print("Hello from greet ")
#     return 1 
# # by default python function returns None
#     # greet ()
#     print(greet())

# def sum2(a, b):
#     return a + b
# a = int(input("enter a number"))
# b = int(input ("enter a number"))
# def factorial_1(n):
#     pass
# # placeholder
#     if n == 0 or n==1:
#      return 1
# d = 1
# for i in range(1, n+1):
#   d = d*i
#   return d
# a = int(input("enter an integer to find fctorial:  "))
# b = factorial_1(a)

# print(f"the factorial of a number {a} is {b} ")

# def strlower(string):
#     STRLOWER1 = ""
#     for i in string:
#         if ord(i) >= ord("A") and ord(i) <= ord("Z"):
#             strlower1 += chr(ord(i) + 32)
#         else:
#             strlower1 += i
#             print(f"string in lower case ={strlower(string)}")
#         string = input("enter a string to convert in to string lower :")
#         print(f"string in lower case ={strlower(string)}")
#         strlower(string)

# p = int(input("enter a number"))
# def prime(n):    
#     if n < 2:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True
# if prime(p):                
#     print(f"{p} is a prime number")
# else:
#     print(f"{p} is not a prime number")

# def ncount (n):
#     i = 0
#     count = 0
#     if n == 0:
#         return 1
#     while n != 0:


# def toggling(string):
#     s = ""
#     for i in string:
#         s = s + chr(ord(i)^32)
#         return s
#     print(toggling("SaIUniVErsity"))

# print(type(5))

# s = "Sai"
# s1 = "Uni"
# print(s%s1)


# object oriented programming
# cylinder
# class cylinder:
#     def __init__(self, h, r):
#         self.h = h
#         self.r = r
#     def volume(self):
#         return 3.14* self.r*self.r*self.h
#     def surface_area(self):
#         return 2 * 3.14*self.r*self.h
# c1 = cylinder(1,1)
# c2 = cylinder(2, 3)
# print("volume of cylinder is", c1.volume())
# print("curved surface area is", c1.surface_area())
# print("volume of cylinder is ", c2.volume())
# print("Curved surface area is", c2.surface_area())

# class person:
#     def __init__(self, name, id, cgpa): 
#         # constructor
#         self.name = name
#         self.id = id
#         self.cgpa = cgpa
#     def details(self): 
#         # method
#         return f"Name : {self.name}, ID : {self.id}, CGPA : {self.cgpa}"
#     def cgpa_checker(self):
#         if self . cgpa> 8:
#             print("Keep it up !")
#         else:
#             print("Work hard !")
#     def  update_cgpa(self, new_cgpa):
#             self.cgpa = new_cgpa
# p1 = person("Audi", 18, 9.4)
# print(p1.details())
# p1.cgpa_checker()
# p2 = person("someone",56, 7.9)
# p2.cgpa_checker()
# p2 .update_cgpa(8.5)
# print(p2.details())
# p1.update_cgpa(6)
# print(p1.details())

# class complex as we have noticed there is nothing defined for complex number
# class complex:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#     def details(self):
#         return f"x : {self.x} and y : {self.y}"
#     def scale(self, value):
#         self.x = value * self.x
#         self.y = value * self.y
#     def magnitude(self):
#         return (self.x*self.x self+ self.y*self.y)**(0.5)
#     def sub_complex(self, other_object):
#         # other_object carriw
#         other_object.x = .x * other_object.x
#         other_object.y = self.y *other_object.y
#         return other_object
# c1 = complex(2,3)
# c2 = complex(1, 2)
# print (c2.details())
# c3 = c1.sub_complex(c2)
# c4 = c1.sub_complex(c2)
# print(c3.details())
# print(c4.details())
# print(c2.details())
# # print(c1.details())
# # print ("magnitude of c1 is ", c1.magnitude())
# # c1.scale(2)
# # print(c1.details())

# class person:
#     def __init__(self,name,age,gender,height):
#        self.name =  name
#        self.age = age
#        self.gender = gender
#        self.height = height
#        self.count = 0
#        def __str__(self):
#            return f"Name : {self.name}\n Age : {self.age} \n Gender : {self.gender} \n height : {self.height}"
# def update_h(self, value):
#     self.height

# class person:
#     def __init__(self, name,age, gender, height):
#         self.__name = name
#         self.__age = age
#         self.__gender = gender
#         self.__height = height
#         self.__count = 0
#     def __str__(self):
#         return f"Name : {self.__name}\n Age : {self.__age} \n Gender : {self.__gender} \n height : {self.__height}"
#     def update(self,age = None, height = None):
#         if age is not None:
#             self.__age = age
#         if height is not None:
#             self.__height = height

#             s1 = person("abc", 19, "M", 160)
#             print (s1)
#             s1.__name ="abcde"
#             # we want to change the value the main function should not change the value
#             s1.update(age = 30)
#             print(s1)

# class person:
#     def __init__(self, term_1, term_2, term_3):
#         self.__term_1 = term_1
#         self.__term_2 = term_2
#         self.__term_3 = term_3
#     def __str__(self):
#         return f"Term 1 : {self.__term_1}\n Term 2 : {self.__term_2} \n Term 3 : {self.__term_3}"   
#     def update(self, term_1 = None, term_2 = None, term_3 = None):
#         if term_1 is not None:
#             self.__term_1 = term_1
#         if term_2 is not None:
#             self.__term_2 = term_2
#         if term_3 is not None:
#             self.__term_3 = term_3
# s1 = person(10, 30, 20)
# print(s1)
# s1.update(term_2 = 35)
# print(s1)

# class TermMarks:
#     def __init_(self,m1 =0, m2 = 0,m3 = -0):
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 =m3
#         if self.m1<0:
#             self.m1 = 0
#         if self.m2<0:
#              self.m2 = 0
#         if self.m3 < 0:
#             self.m3 = 0
#     def __str__(self):
#                 return f"Test 1 : {self.m1} \n Test 2 : {self.m2} \n Test 3:{self.m3}"
# t1 = TermMarks()
# print(t1)
# t2 = TermMarks(12,45,90)
# print(t2)
# t2 = TermMarks(-1,34,35)
# print(t2)

# print(type(5))

# l = []
# print(type(l))
# l.append(1.2)
# l.append(6)
# l.append(56)
# l.append(100)
# l.append("university")
# print(l)
# # (first argument is index, value)
# l.insert(2, 2026) 
# print(l)
# l.pop(3)
# print(l)
# print(l[-1])
# print(l[-2])
# l.pop()
# print(l)
# l.remove(6)
# print(l)

# l = [2,3,5,"youname",2.4,[1,2,3]]
# for i in range(5, -1, -1):
#     print(i,l[i])
# # another way (length is unknown)
# for i in l:
#     print(i)
# for i in range(7):
#     print(l[3][i], end = ",")
# print(l[3][3])
# print(l[5][0])
# print(l[5][1])
# print(l[5][2]) 

# l = list(map(int, input("Enter numbers ").split(" ")))

# print(l)
# finding the maximum and minimum element in the list
# l = [1, 2, 3, 4, 5, 6]
# max = l[0]
# min = l[0]
# for i in l:
#     if i > max:
#         max = i
#     if i < min:
#         min = i
# print("Maximum element in the list is ", max)
# print("Minimum element in the list is ", min)

#find average and sum of the numbers in the list
# l = list(map(int, input("Enter numbers ").split(" ")))
# sum = 0
# for i in l: 
#     sum += i
# print("Sum of the numbers in the list is ", sum)
# average = sum / len(l)
# print("Average of the numbers in the list is ", average)

# l1 = [[],[]]

# l1[0].append(23)
# l1[1].append(34)
# l1.append(99)
# print(l1)

# dictionary
# d = {"name": "Alice", "age": 30, "city": "New York"}
# print(d)
# print(d["name"])
# d["age"] = 31
# print(d)

# find the list that should remove duplicates
# l=list(map(int, input("Enter numbers ").split(" ")))
# l_1 =[]

# for i in l:
#     if i not in l_1:
#         l_1.append(i)
# print(l_1)

# find the number that has the maximum and minimum occurences in the list
# l=list(map(int, input("Enter numbers ").split(" ")))
# d = {}
# for i in l:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1
# max_count = 0
# max_num = l[0]
# min_count = float('inf')
# min_num = l[0]
# for num, count in d.items():
#     if count > max_count:
#         max_count = count
#         max_num = num
#     if count < min_count:
#         min_count = count
#         min_num = num
# print(f"The number with the maximum occurrences is {max_num} with {max_count} occurrences.")
# print(f"The number with the minimum occurrences is {min_num} with {min_count} occurrences.")

# dictionary
# Key and value
# d1 = {}
# print(type(d1))

# l = [45, 67, 98]
# print(l[0])
# # key : value
# d1 = {}
# # key : value
# # d2 = {"A":4, "B":5}
# d2 = {"Abc":4, "Bplpl":5,"1":8,"2":90}
# # print(d2["Abc"])
# # print(d2["Bplpl"])
# print(d2["1"])
# print(d2.keys())
# print(d2.values())
# print(type(d1))


# l = "saiuniversity_chennai_tamil_nadu"


# find the which  number of occured more  number of the elements by using key and value method
# l = [1,1,1,2,2,2,3,3,3,4,4,4,4,4,4]
# d1 = {}
# for i in l:
#     if i not in d1:
#         d1[i] = 1
#     else:
#         d1[i] += 1
# max_count = 0
# max_num = l[0]
# for num, count in d1.items():
#     if count > max_count:
#         max_count = count
#         max_num = num
# print(f"The number with the maximum occurrences is {max_num} with {max_count} occurrences.")















# # # l = "saiuniversity_chennai_tamil_nadu"
# # d1 = {}
# # for i in l:
# #     if i not in d1:
# #         d1[i] = 1
# #     else:
# #         d1[i] += 1
# # print(d1)
# d1 = {}
# d1 = list(map(int, input("Enter numbers ").split(" ")))


# for i in d1:
#     if i not in d1:
#         d1[i] = 1
#     else:
#         d1[i]+=1

# max = d1[i]
# key = i

# for i in d1.keys():
#     if d1[i] > max:
#         key = i

# print(f"{key} occured {d1[key]} times")


# # find the maximum and minimum of numbers
# d = list(map(int, input("Enter numbers ").split(" ")))
# max = d[0]
# min = d[0]
# for i in d:
#     if i > max:
#         max = i
#     if i < min:
#         min = i
# print(f"The maximum number is {max}")
# print(f"The minimum number is {min}")










# d = {}
# for i in l:
#     if i not in d:
#         d[i] = 1
#     else:
#         d[i] += 1  
# max_count = 0
# max_num = l[0]
# for num, count in d.items():
#     if count > max_count:
#         max_count = count
#         max_num = num
# print(f"The number with the maximum occurrences is {max_num} with {max_count} occurrences.")

# suppose we have a string like
# s = "aabbbccccc"
# we have to keep extra characters aside and print the string like
# s1 = "abc"
# s2 = "abcc"
# s = "aabbbccccc"
# s1 = ""
# s2 = ""
# for i in s:
#     if i not in s1:
#         s1 += i
#     else:
#         s2 += i
         

# s3 = s1 + "_" + s2
# print(s3)


# graph
# d1 = {"A":["B","D","E"],"B":["A"],"C":["B","E"],"D":["C","A"],"E":["C","A"]}

# n1 = input("Enter first node : ")
# n2 = input("Enter second node : ")
# print(d1.keys())
# print(d1["A"])
# if n1 in d1.keys():
#     if n2 in d1[n1]:
#         print("True")
#     else:
#         print("False")
# else:
#     print("Invalid")

# we want to find we can reach from n1 to n2 by using only n1's neighbours
# n1 = input("Enter first node : ")     
# n2 = input("Enter second node : ")    














# Create a function seperate that takes a string str(all lowercase characters) as its aregument, groups like characters into strings,
#  and returns a list of these strings. Do not use any built-in string library function.
# seperate (cartoon) = [c,a,r,t,oo,n]
# Dups(network) = [n,e t, w, o, r, k]
# dups(aabbcc) = [aa, bb, cc]
# moveDups(cccbbaaa) = [ccc, bb, aaa] by using dictionary function should not use 
# using dictionary count the characters
# def seperate(str):
#     d = {}
#     for i in str:
#         if i not in d:
#             d[i] = 1
#         else:
#             d[i] += 1
#     result = []
#     for k, v in d.items():
#         result.append(k * v)
#     return result
# print(seperate("cartoon"))
# print(seperate("network"))  
# print(seperate("aabbcc"))
# print(seperate("cccbbaaa"))

# def moveDups(s):
#     d1 = {}
#     s1 =" "
#     s2 = " "
#     for i in s:
#         if i not in d1.keys():
#             d1[i] =1
#             s1 = s1 +i
#         else:
#             d1[i] += 1
#             s2 = s2 +i
#     return s1+"_"+s2
# print(moveDups("aabbbcccc"))

#  create function
# l = list ,s =target sum
# def target_sum(l, s):
#     res =[]
#     for i in range(len(l)):
#         for j in range(i+1,len(l)):
#             for k in range(i+1,len(l)):
#              if l[i] + l[j] + l[k] == s:
#                 res.append((l[i], l[j],l[k]))
#     print(res)
# target_sum([1,2,3,4,2,1,34,1],3) 

# slicing

# l1 = [1, 24, 5, 6, 7, 8, 9, 92, 42]
# # [start : end -1]
# l2 = l1[2:5]
# # [start: end -1 : steps ] //1, 3, 5
# l3 = l1[1:6:2]
# print(l3)
# # [0:7 -1]
# l4 = l1[:7]
# print(l4)
# l5 = l1[::-1]
# print(l5)
#  create longest subsequence from the list
# 1 2 3 4 5 81 5 91 4 1
# l = list(map(int(input("Enter numbers").split(" "))))
# max_length = 0
# ind2 = 0
# for i in range(len(l)):
#     count = 1
#     ind = i
#     for j in range(i+1,len(l)-1):
#         if l[j+1]>l[j]:
#             count+=1
#         else:
#             break

#     if count>max_length:
#          max_length =count
#          ind2 = ind
# print(max_length)
# print(l[ind2:max_length])

# comprehension
# l = [i for i in range(0,5)]
# print(l)
# l1 = [i *i for i in range(7)]
# print(l1)   
# l2 = [i for i in range(0,10) if i%2 == 0]
# print(l2)
# #dictionary
# d1 = {i:i*i for i in range(1,7)}
# print(d1)
# d2 = {i:chr(i) for i in range(65, 80)}
# print(d2)
# tuple
# t1 = ()
# print(type(t1))
# t2 = (12,4,45,7)
# print(t2[1])
# # t2[1] = 45
# print(t2[::-1])
# t3 =(2,35,5,[])
# print(t3)
# t3[3].append(45)
# print(t3)
# # casting
# l = [1,2,3,4,5]
# t5 = tuple(l)
# print(t5)

# question 1
# t = (3,1,4,2,42,52,14)
# we wan to do sorted tuple
# t1 = tuple(sorted(t))
# print(t1)

# l =["red", "orange", "blue"]
# l1 = ["red", "orange", "blue"]
# l1= l
# l1.append("brown")
# print(l)
# I want to copy a element using append but it should not reflect to l
# l2 = l.copy()
# l2.append("yellow")
# print(l)
# print(l2)

# l = ["red", "orange", "violet"]
# l1 = l[:]
# l1.append("brown")
# print(l)
# print(l1)

# #recursive function
# def mult(a,b):
#     if b == l:
#         return a
#     else:
#         return a + mult(a, b-1)
#     print(mult(5, 3))


# fibbonaci series using recursive function
# def fibbonacci(n):
#     if n==0:
#         return 0
#     elif n==1:
#         return 1
#     else:
#         return fibbonacci(n-1) + fibbonacci(n-2)
# for i in range(10):
#     print(fibbonacci(i), end = " ")

# using recursive functon find the ways to get amount = 6 by using coins of 1,2,5
# def count_ways(amount, coins):
#     if amount == 0:
#         return 1
#     if amount < 0:
#         return 0
#     if len(coins) == 0 and amount > 0:
#         return 0
#     return count_ways(amount, coins[:-1]) + count_ways(amount - coins[-1], coins)
# amount = 12
# coins = [1, 2, 5]

# print(count_ways(amount, coins))
