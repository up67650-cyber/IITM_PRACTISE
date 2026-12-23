# P1. Print all even numbers from 1 to 20 using a while loop.

# i = 1
# while i <= 20:
#     if i % 2 == 0:
#         print(i)
#     i += 1

# P2. Print the numbers 1 to 5, then print Done once the loop ends.

# i = 1
# while i <= 5:
#     print(i,end = " ")
#     i += 1
# print("done")


# P3.Loop through the string "Elephant" and print each character.

# n = "Elephant"
# for i in n:
#     print(i,end = " ")

# P4 Print every 3rd number from 0 to 30 using range().

# for i in range(0,31,3):
#     print(i,end = " ")

# P5. Print a 5 × 5 grid of stars using nested for loops.

# for i in range(1,6):
#     for j in range(5):
#         print("*",end = "")
#     print()

# P5. Print 3 x 4 = 12 using all three formatting methods.

# a, b = 3, 4
# print('%d x %d = %d' % (a, b, a*b))
# print('{0} x {1} = {2}'.format(a, b, a*b))
# print(f"{a} x {b} = {a*b}")

# P6 Print 2026-09-18 from three separate values using sep.
# print('2026', '12', '23', sep='-')

# P6 Loop through 1 to 100 and stop as soon as you hit a number divisible by 7.

# for i in range(1,101):
#     if i % 7 == 0:
#         print(i)
#         break


# P7. Print the numbers 1 to 10, skipping multiples of 3.

# for i in range(1,11):
#     if i % 3 == 0:
#         continue
#     print(i,end = " ")

# P8. Write a program that finds all prime numbers between 1 and 50.

# for num in range(2, 51):
#     flag = True
#     for i in range(2, num):
#         if num % i == 0:
#             flag = False
#             break
#     if flag:
#         print(num, end=" ")

# P9.Print the above pattern
# *
# **
# ***
# ****

# for i in range(1,15):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# P10 Print question 9 reverse pattern

# for i in range(1,15):
#     for j in range(i,15):
#         print("*",end = " ")
#     print()