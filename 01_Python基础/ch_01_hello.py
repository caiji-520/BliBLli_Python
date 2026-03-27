# print("hello")
# print("world")


# 1、深入理解：import 的机制 会自动导入builtins模块，并且创建一个名为builtins的变量，指向builtins模块
import builtins

builtins.print("builtins")
print(builtins.hasattr(builtins, '__dict__'))


# 2、批量使用内置函数
functions = ['str', 'int', 'list', 'dict']
for func_name in functions:
    func = getattr(builtins, func_name)
    print(f"{type(func_name)}: {builtins.type(func)}")
    print(f"{func_name}: {func}")


print("="*50)
print("=== 6. 实际使用示例 ===\n")

# 使用获取到的类型对象创建实例
for func_name in ['str', 'int', 'list', 'dict']:
    func = getattr(builtins, func_name)

    # 根据不同类型传入不同参数
    if func_name == 'str':
        instance = func(12345)
    elif func_name == 'int':
        instance = func("999")
    elif func_name == 'list':
        instance = func((1, 2, 3))
    elif func_name == 'dict':
        instance = func(a=1, b=2)

    print(f"用 {func_name} 类型创建实例：{instance}")
    print(f"  实例类型：{type(instance).__name__}")
    print()


class Person:
    pass

# 验证 1：type 在 builtins 中
print('type' in dir(builtins))
print(dir(builtins))

