class Tool(object):

    # 使用赋值语句定义类属性，记录所有工具对象的数量
    count = 0

    def __init__(self, name, count) -> None:
        self.name = name
        # 实例属性
        self.count = count

        # 每次创建对象都会调用初始化方法
        Tool.count += 1


# 1.创建工具对象
tool1 = Tool("斧头", 1)
tool2 = Tool("锤子", 2)
tool3 = Tool("水桶", 3)

# 2.输出工具对象的数量
print(Tool.count)
print(tool1.count)
