# print first character of "Cybersecurity"
# print("Cybersecurity"[0])

# Print last character
# print("Cybersecurity"[-1])

# find length of programming
# word = "Programming"
# print(len(word))

# convert text into uppercase
# word = "hello world"
# print(word.upper())

# word in reverse
# word = "Python"
# print(word[::-1])

# word = input("Enter a string: ")

# rev = word[::-1]
# print("reversed string:", rev)


# text = input("Enter a string: ")
# count = 0
# for ch in text:
#     if ch in "aeiouAEIOU":
#         count+=1
# print("Number of vowels:", count)

# word = input("Enter a string: ")
# if word == word[::-1]:
#     print("Palindrome")
# else:
#     print("Not palindrome")

# text = input("Enter a string: ")
# count = 0
# for ch in text:
#     count += 1
# print("Total characters:", count)

# text = input("Enter a sentence: ")
# new_text = text.replace(" ", "")
# print("without spaces:", new_text)

# word = "Cyber security"
# print("Cyber security"[0])
# print("Cyber security"[-1])

# word = input("Enter a string")
# count = 0
# for ch in word:
#     if ch.isalpha() and ch not in "aeiouAEIOU":
#         count+=1
# print("Number of consonants:",count)

# text = input("Enter a string: ")
# if "Python" in text:
#     print("Python is present")
# else:
#     print("Python is not present")

# text = input("Enter a string: ")

# vowels = 0
# consonants = 0
# digits = 0

# for ch in text:
#     if ch.isalpha():
#         if ch in "aeiouAEIOU":
#             vowels += 1
#         else:
#             consonants += 1
#     elif ch.isdigit():
#         digits += 1
# print("Number of vowels", vowels)
# print("Number of consonants", consonants)
# print("Number of digits", digits)

# text = input("Enter a string: ")
# result = ""
# for ch in text:
#     if ch not in "aeiouAEIOU":
#         result += ch
      
# print("String without vowels", result)


# str1 = input("Enter first string: ")
# str2 = input("Enter second string: ")

# str1 = str1.replace(" ", "") . lower()
# str2 = str2.replace(" ", "") . lower()

# if sorted(str1) == sorted(str2):
#     print("Anagram")
# else:
#     print("Not anagram")

# text = input("Enter a string: ")

# visited = ""
# for ch in text:
#     if ch not in visited:
#         count = 0
#         for i in text:
#             if ch == i:
#                 count += 1
#                 print(ch, ":", count)
#                 visited = ch

# text = input("Enter a sentence: ")
# words = text.split()
# longest = ""
# for word in words:
#     if len(word)> len(longest):
#         longest = word
# print("logest word:", longest)