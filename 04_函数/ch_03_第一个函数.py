# 注意：定义好函数之后，只表示这个函数封装了一段代码而已
# 如果步主动调用函数，函数是不会主动执行的
def say_hello():
    
    print("hello 1")
    print("hello 2")
    print("hello 3")

# 调用函数
say_hello()


def change(a):
    print(id(a))  # 指向的是同一个对象
    a = 10
    print(id(a))  # 一个新对象


a = 1
print(id(a))
change(a)
