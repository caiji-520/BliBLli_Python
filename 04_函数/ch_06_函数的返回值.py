def sum_2_num(num1, num2):
    """对两个数字求和"""

    return num1 + num2
    # return 表示返回，下方的代码不会被执行到
    # num = 1000

# 调用函数，并使用 result 变量接受计算结果
result = sum_2_num(10, 20)

print("计算结果是 %d" % result)



# 返回多个变量
def multi_add_2_num(num1, num2):
    """对两个数字求和"""

    add = num1 + num2
    multi = num1 * num2

    return add, multi

# 调用函数，并使用 result 变量接受计算结果
a,b = multi_add_2_num(10, 20)
print(f"{a},{b}")