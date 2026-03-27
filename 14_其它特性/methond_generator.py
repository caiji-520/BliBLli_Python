# 装饰器
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print('start')
        func(*args, **kwargs)
        print('end')
    return wrapper

@my_decorator
def target_function(name):
    print('target_function %s', name)

target_function('小明')

