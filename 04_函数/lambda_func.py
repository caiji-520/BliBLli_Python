func = lambda a: a + 1
# print(func(1))
# print(func)


List = [("hwh",1), ("zj",2), ("lj",3)]
m = max(List,key=lambda x:x[1])

print(m)

print(sorted(List, key=lambda x: x[1], reverse=True))


# filter()