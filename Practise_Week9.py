# P1. Print the number of students and the class average.
# marks = []
# with open("Marks.txt") as a:
#     for line in a:
#         m = int(line.split()[1])
#         marks.append(m)
# print(len(marks))
# print(sum(marks) // len(marks))

# P2. Print every line in upper case, without blank lines in between.

# with open("Marks.txt") as a:
#     for line in a:
#         line = line.rstrip()
#         print(line.upper())

# P3. Find the longest line, without its newline.

# flname = 'mbox-mini.txt'
# top = ''
# with open(flname) as a:
#     for line in a:
#         line = line.rstrip()
#         if len(line) > len(top):
#             top = line
# print(top)
# print(len(top))

# P4. Add up the valid marks in scores.txt. Skip blank lines. Report bad marks

# total = 0
# with open('Marks.txt') as fh:
#     for line in fh:
#         row = line.strip()
#         if row == '':
#             continue
#         name, m = row.split(',')
#         try:
#             total += int(m)
#         except ValueError:
#             print('bad mark for',
#                   name)
# print('total =', total)


# P5. Print only the text after Subject: for each email.

# fname = 'mbox-mini.txt'
# key = 'Subject: '
# with open(fname) as fh:
#     for line in fh:
#         if line.startswith(key):
#             s = line[len(key):]
#             print(s.rstrip())

# P6. Write count_lines(fname). It returns the number of lines, or −1 if the file does not exist

# def count_lines(fname):
#     try:
#         with open(fname) as fh:
#             L = fh.readlines()
#             return len(L)
#     except FileNotFoundError:
#         return -1

# print(count_lines('marks.txt'))
# print(count_lines('ghost.txt'))


