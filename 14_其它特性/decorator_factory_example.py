def custom_decorator(message):
    """装饰器工厂"""

    def decorator(func):
        """真正的装饰器"""

        def wrapper():
            """包装函数 - 这才是实际被调用的函数"""
            print(f"=== {message} ===")
            func()  # 调用原始函数
            print(f"=== 结束 ===")

        return wrapper  # 返回包装函数

    return decorator


@custom_decorator("开始执行")
def say_hello():
    print("Hello!")

# 调用
say_hello()

