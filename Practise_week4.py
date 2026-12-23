# P1 Create a list of your 5 favourite movies and print it.

# movies = ["ONE PIECE","BLACK CLOVER","CHAINSAW MAN","SOLO LEVELING","SPY X FAMILY"]
# print(movies) 

# P2 Given l = [10, 20, 30, 40, 50], print the 1st, 3rd, and last item using indexing.

# l = [10, 20, 30, 40, 50]
# print(l[0])
# print(l[2])
# print(l[-1])

# P3 Start with l = [1, 2, 4, 5]. Insert 3 at the correct position so the list stays in order.

# l = [1, 2, 4, 5]
# l.insert(2,3)
# print(l)

# P4 Given l = [5, 10, 15, 20, 25], remove 15 by value, then delete the last item using del.

# l = [5, 10, 15, 20, 25]
# l.remove(15)
# print(l)
# del l[-1]
# print(l)

#P4. Ask the user for a name and check whether it exists in a list of registered students.

# students = ["Asha", "Ravi", "Meera","Anjali","Utkarsh","Sujal","Trisha"]
# name = input("Enter a name : ")
# if name in students:
#     print(f"{name} is registered")
# else:
#     print(f"{name} is not registered")


#P5 Merge two lists of even and odd numbers into one combined, sorted list.
# even_list = [2,4,6,8]
# odd_list = [1,3,5,7,9]
# even_list.extend(odd_list)
# even_list.sort()
# print(even_list)

# P6 Loop through a list of numbers and print only the ones greater than 10.

# nums = [3, 12, 7, 18, 9, 25]
# for n in nums:
#     if n > 10 :
#         print(n)


# P7.Write your own selection-sort program to sort a list of 8 numbers in descending order.
# l = [33, 7, 19, 2, 41, 15, 8, 27]
# x = []
# while len(l) > 0:
#     maxVal = l[0]
#     for i in range(len(l)):
#         if l[i] > maxVal:
#             maxVal = l[i]
#     x.append(maxVal)
#     l.remove(maxVal)
# print(x)