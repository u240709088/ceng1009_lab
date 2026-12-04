# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# a = [1, 2, 3]
# b = [4, 5 ,6]
# combine_lists(a, b)

# def check_palindrome(lıst):
#      reversed_lıst = []
#      for i in lıst:
#         reversed_lıst.insert(0,i)
#         if list == reversed_lıst:
#             print("palindrome")
#         else:
#             print("not palindrome")
# a = [1,2,3,4,5]
# check_palindrome(a)

# def filter_range(a_list):
#     result = []
#     for item in a_list:
#         if 10 <= item <= 20:
#             result.append(item)
#     return result
# a = [5,10,25,50,51,33,8]
# print(filter_range(a))

# def interleaveStrirng(s1,s2):
#     result = ""
#     for i in range (len(s1)):
#         result += s1[i] + s2[i]
#     return result
#
# print(interleaveStrirng("CAT","DOG"))

# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
# print(factorial(5))
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += int(digit)
#     return total == n
#
# passed = 0
# failed = 0
# total = 0
# count = 0
# score = int(input("Enter score:"))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score:"))
#
# print("passed:", passed)
# print("failed:", failed)
# if count == 0:
#     print("Score:", score)
# else:
#     print("Score:", score)
#
# print("total:", total)
# print("count:", count)

# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)
