class Woman:

    def __init__(self, name) -> None:

        self.name = name  # 公有属性
        self.__age = 18  # 私有属性
        self._sex = "男"

    def __secret(self):
        # 在对象的方法内部，是可以访问对象的私有属性的
        print("%s 的年龄是 %d 性别是 %s" % (self.name, self.__age, self._sex))

    def getattrValue(self, item):
        return self.__getattribute__( item)

a = Woman("小芳")

# 私有属性，在外界不能直接访问
# print(a.__age)
print(a._sex)

#
# 私有方法，同样不允许在外界直接访问
a.__secret()
# print(a._Woman__secret())