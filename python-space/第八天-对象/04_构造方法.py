# 1. 核心知识点
# 构造方法固定写法：__init__
# 作用：创建对象时，自动执行，用来初始化对象的成员变量（给属性赋值）
# 必须自带第一个参数：self

class Person:
    # 构造方法
    def __init__(self, name, age):
        # self.属性 = 传入的值
        self.name = name   # 成员变量
        self.age = age
        # 创建对象，自动触发 __init__
    p = Person("张三", 20)
    print(p.name)
    print(p.age)

    # 无参构造  不写 __init__ 时，Python 会自带空的默认构造方法
    class Person:
        pass
    p = Person()  # 正常创建对象