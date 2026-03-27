def demo1():

    # 1.使用 global 语句声明变量为全局变量
    # 2.使用赋值语句修改全局变量的值
    global num
    num = 99
    print("demo1() ==> %d" % num)