
# 函数形式的类装饰器
def log_class(cls):
    """类装饰器，在调用方法前后打印日志"""
    class Wrapper:
        def __init__(self, *args, **kwargs):
            self.wrapped = cls(*args, **kwargs)  # 实例化原始类
        
        def __getattr__(self, name):
            """拦截未定义的属性访问，转发给原始类"""
            return getattr(self.wrapped, name)
        
        def display(self):
            print(f"调用 {cls.__name__}.display() 前")
            self.wrapped.display()
            print(f"调用 {cls.__name__}.display() 后")
    
    return Wrapper  # 返回包装后的类

@log_class
class MyClass:
    def display(self):
        print("这是 MyClass 的 display 方法")

obj = MyClass()
obj.display()



# 类形式的类装饰器（实现 __call__ 方法）
class SingletonDecorator:
    """类装饰器，使目标类变成单例模式"""

    def __init__(self, cls):
        print("SingletonDecorator __init__")

        self.cls = cls
        self.instance = None


    def __call__(self, *args, **kwargs):
        """拦截实例化过程，确保只创建一个实例"""
        print("SingletonDecorator __call__")

        if self.instance is None:
            self.instance = self.cls(*args, **kwargs)
        return self.instance

    def display(self):
        print(f"调用 {self.instance .__name__}.display() 前")
        self.instance.display()
        print(f"调用 {self.instance .__name__}.display() 后")


@SingletonDecorator
class Database:
    def __init__(self):
        print("Database __init__")

    def __call__(self, *args, **kwargs):
        """拦截实例化过程，确保只创建一个实例"""
        print("Database __call__")

db1 = Database() # == db1 = SingletonDecorator().__call__(Database)
db2 = Database() # 这里Database指向SingletonDecorator对象实例，不会再调用SingletonDecorator的__init__，
                 # 但是调用装饰器对象都会触发调用__call__
print(db1 is db2)  # True，说明是同一个实例

"""
╔══════════════════════════════════════════════════╗
║          为什么 __init__ 不调用？                ║
╠══════════════════════════════════════════════════╣
║                                                  ║
║  简单回答：                                      ║
║  ────────────                                    ║
║  因为装饰器实例在 @decorator 时就创建好了        ║
║  后续调用 Database() 用的是已有的实例            ║
║  当然不会再调用 __init__！                       ║
║                                                  ║
║  技术细节：                                      ║
║  ────────────                                    ║
║  1. @SingletonDecorator 执行时：                 ║
║     - 创建 SingletonDecorator 实例               ║
║     - 调用 __init__(Database 类)                 ║
║     - Database 变量指向这个实例                  ║
║                                                  ║
║  2. db1 = Database() 执行时：                    ║
║     - Database 已是实例，不是类                  ║
║     - 调用实例的 __call__() 方法                 ║
║     - 不会再次创建实例                           ║
║                                                  ║
║  3. db2 = Database() 执行时：                    ║
║     - 同上，还是调用 __call__()                  ║
║     - __init__ 早就不需要调用了                  ║
║                                                  ║
║  核心：                                          ║
║  ─────                                           ║
║  __init__ 是实例构造函数，只在创建实例时调用     ║
║  装饰器实例只创建一次，所以 __init__ 只调用一次  ║
║                                                  ║
╚══════════════════════════════════════════════════╝
"""