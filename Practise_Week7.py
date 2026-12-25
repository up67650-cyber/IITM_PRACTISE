# P1 Create two sets of numbers and print their union, intersection and difference.

# s1 = {1,2,3,4,5}
# s2 = {4,5,6,7,8}
# print(s1 | s2, s1 & s2, s1 - s2)

# P2 Show what happens when discard() and remove() are both called on an element that is not in the set.

# s1 = {1,2,3,4,5,6}
# s1.discard(6)
# print(s1)
# s1.discard(9)
# print(s1)
# s1.remove(2)
# print(s1)
# s1.remove(9)
# print(s1)

# P3 Convert a list with duplicate values into a set, and explain what happens to the duplicates

# nums = [1, 2, 2, 3, 3, 3]
# unique = set(nums)
# print(unique)

# P4 Build a dictionary of 3 students and their marks, then update one mark and add a new student.

# d = {"st1" : 79, "st2" : 80, "st3": 90}
# d["st4"] = 100
# print(d)


# P5 Look up a missing key with both get() and [], and explain the difference in behaviour.
# d = {'a': 1}
# print(d.get('b'))

# d = {'a': 1}
# print(d['b'])

# P6 terate over a dictionary's items() and print each key alongside its value doubled.

# d = {'st1': 79, 'st2': 80, 'st3': 90, 'st4': 100}
# for k, v in d.items():
#     print(k, v * 2)


# P7 Given a list of words, build a dictionary counting how many times each word appears.

# words = ['cat', 'dog', 'cat', 'bird', 'dog', 'cat']
# counts = {}
# for w in words:
#     counts[w] = counts.get(w, 0) + 1
# print(counts)