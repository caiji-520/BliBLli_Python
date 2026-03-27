import sys

list = [1, 2, 3]

list1 = list
list2 = list

print(sys.getrefcount(list))

del list1
print(sys.getrefcount(list))

del list
print(sys.getrefcount(list2))