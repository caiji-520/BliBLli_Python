# ------全局变量和局部变量
#全局变量
global_var: int = 10;

def func(i):
    # 局部变量
    i = i + 10
    # 可以取到全局变量的值
    # print(global_var)

    # 不可以修改全局变量的值
    # global_var = global_var + 100

    #修改全局变量
    # 1、先声明变量
    global global_var
    # 2、再使用
    global_var = global_var + 100

    print(global_var)


func(i=10)
print(global_var)



