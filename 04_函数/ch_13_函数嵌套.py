
# res = globals()
# print(res)
a = 100

def outer():
    """外部函数"""
    outer_var = 99
    a = 10

    def inner():
        """内部函数"""
        # a = 1
        nonlocal a
        # a = 100
        inner_var = 99
        nonlocal outer_var
        outer_var = outer_var + 100
        print("内部函数")
        print(a, outer_var, inner_var)

    # 调用内部函数
    inner()
    res = locals()
    print(res)
    print("外部函数")


outer()