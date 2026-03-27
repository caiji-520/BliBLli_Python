"""
格式

def decorator_function(original_function):
    def wrapper(*args, **kwargs):
        # 这里是在调用原始函数前添加的新功能
        before_call_code()

        result = original_function(*args, **kwargs)

        # 这里是在调用原始函数后添加的新功能
        after_call_code()

        return result
    return wrapper

# 使用装饰器
@decorator_function
def target_function(arg1, arg2):
    pass  # 原始函数的实现


target_function = decorator_function(target_function)
等价于(将函数名称视为变量)
target_function = wrapper
"""

#无参装饰器
def decorator(func):
    """装饰器"""
    def wrapper(*args, **kwargs):
        print("*" * 50)
        print("开始执行")
        # 调用被装饰的函数
        func(*args, **kwargs)
        print("结束执行")
        print("-" * 50)
    return wrapper


@decorator
def func():
    print("test")
print(func) # <function decorator.<locals>.wrapper at 0x107c6fa00>

#有参装饰器
def decorator_parms(func):
    """装饰器"""
    def wrapper(*args, **kwargs):
        print("*" * 50)
        print("开始执行")
        # 调用被装饰的函数
        func(*args, **kwargs)
        print("结束执行")
        print("-" * 50)
    return wrapper


@decorator_parms
def func_parms(name, age):
    print(f"test-{name},age={age}")

func_parms("zhangsan",age=18)
