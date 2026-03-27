"""
闭包的概念：
1、嵌套函数
2、内部函数引用了外部函数的变量
3、返回值是内部函数
"""


def outer():
    """外部函数"""
    a = 10
    def inner():
        """内部函数"""
        print("内部函数")
        b = a + 90
        return b

    print("外部函数")
    return inner

inner_func = outer()

var = inner_func()
print(var)