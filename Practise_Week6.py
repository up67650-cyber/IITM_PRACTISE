# P1 Create a list of 5 numbers, append two more, remove the smallest, then sort it.

# a = [1,9,3,5,4]
# a.extend([6,7])
# print(a)
# a.remove(1)
# a.sort()
# print(a)

# P2. Predict the output when b = a vs c = a.copy(), then b[0] and c[0] are both changed

# a = [1, 2, 3]

# b = a
# c = a.copy()

# b[0] = 99
# c[0] = 77

# print(a)   # [99, 2, 3]
# print(b)   # [99, 2, 3]
# print(c)   # [77, 2, 3]
#             #  SHALLOW COPY TRAP
# a = [[1, 2], [3, 4]]
# c = a.copy()

# c[0][0] = 99      # reaches INTO the shared inner list

# print(a)   # [[99, 2], [3, 4]]   ← a changed!
# print(c)   # [[99, 2], [3, 4]]


# P3. Create a tuple containing a list, then modify an item inside that nested list.

# t = (1,2,[3,4])
# t[2][0] = 6
# print(t)

# p4. Combine two tuples with + and repeat one with *, and predict each output.

# t = (1,2,3,4)
# t1 = (5,6,7,8)
# print(t + t1)
# print(t * 2)