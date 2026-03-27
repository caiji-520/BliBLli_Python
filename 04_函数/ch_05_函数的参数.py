def sum_2_num(num1, num2):
    """对两个数字的求和"""

    # num1 = 10
    # num2 = 20
    res = num1 + num2
    print("%d + %d = %d" % (num1, num2, res))

sum_2_num(10, 20)


# 不定长参数
def printinfo(arg1, *vartuple):
    "打印任何传入的参数"
    print("输出: ")
    print(arg1)
    for var in vartuple:
        print(var)
    return


# 调用printinfo 函数
printinfo(10)
printinfo(70, 60, 50)


def print_nums1(*args, **kwargs):
    print(args)
    print(kwargs)

def print_nums(var1, *args, **kwargs):
    print(var1)
    print(args)
    print(kwargs)

print_nums(1,2,3,4,5,6,7,8,9,10, name="zhangsan", age=18)

print_nums1(1,2,3,4,5,6,7,8,9,10, name="zhangsan", age=18)
print_nums1()


# defalut value

def defalut_value(var1, var2=10):
    print(var1, var2)

defalut_value(1,20)