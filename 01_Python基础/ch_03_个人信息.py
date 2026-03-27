"""
- 姓名：小明
- 年龄: 18岁
- 性别：是男生
- 身高: 1.75米
- 体重: 75.0公斤
"""

# 在 Python 中，定义变量时是不需要指定变量的类型的
# 在运行的时候，Python 解释器，会根据与赋值语句等号右侧的数据
# 自动推导出变量中保存数据的准确类型

name = "小明"
print(id( name))
name = "hwh"
print(id( name))

age = 18
print(id( age))
age = 20
print(id( age))

# bool 表示是一个布尔类型，真 True 或者假 False
gender = True
height = 1.75
weight = 75.0
print(name)

var = height + weight
print(type(var))

print(float.__class__)
