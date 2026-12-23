# Evaluate (5 > 2) and (10 < 20).
# print((5 > 2) and (10 < 20))

# Print "thon" from "Python" using slicing.
# n = "Python"
# print(n[2:])

# Print "Hi" five times using string replication.
# n = "Hi"
# print(n * 5)


# P1.Take an integer as input and decide whether it is even or odd. A number is even when dividing by 2 leaves remainder 0.

# n = int(input("Enter a number : "))

# if n  % 2 == 0:
#     print("EVEN")
# else:
#     print("ODD")

# P2. Decide whether the last digit of a number is 0, 5 or something else. A last digit of 0 or 5 means the number is divisible by 5; among those, divisible by 10 means the last digit is 0. That is a nested if.

# n = int(input("Enter a number : "))
# if n % 5 == 0:
#     if n % 10 == 0:
#         print("0")
#     else:
#         print("5")


# Problem 3: Student Grade

# Write a program to read a student's marks and display the corresponding grade.

# | Grade | Marks            |
# |-------|------------------|
# | A     | > 90 and ≤ 100   |
# | B     | > 80             |
# | C     | ≥ 70             |
# | D     | ≥ 60             |
# | E     | ≤ 60 and > 0     |


# marks = int(input("Enter a marks : "))
# if marks > 90 and marks <= 100:
#     print("A")
# elif marks > 80:
#     print("B")
# elif marks >= 70:
#     print("C")
# elif marks >= 60:
#     print("D")
# else:
#     print("E")


# P4. A flowchart problem: travel from City A to City B. First ask whether the trip time is longer or shorter than a threshold, then compare the price with a threshold to pick coach/train (long trip) or red-eye/daytime flight (short trip).

# print("Travel from City A to City B")

# time = int(input("Enter time: "))
# longer = int(input("Define longer: "))

# if time >= longer:
#     price = int(input("Enter price: "))
#     higher = int(input("Define higher: "))

#     if price >= higher:
#         print("Train")
#     else:
#         print("Coach")
# else:
#     price = int(input("Enter price: "))
#     higher = int(input("Define higher: "))

#     if price >= higher:
#         print("Daytime Flight")
#     else:
#         print("Red Eye Flight")

# print("Arrive City B")